import json

from datetime import datetime
from enum import Enum
from pathlib import Path

import allure

from common.common.api_client import ApiClient
from common.common.ch_actions import (
    get_additional_filters,
    get_str_ch_columns,
    get_type_stat_format,
)
from common.common.ch_client import CHClient
from common.common.db_client import DbClient
from common.common.waiters import wait_for
from common.common.yt_client import YTClient
from common.core.intake.models import (
    IntakeGetDataResponse,
    IntakeGetModelResponse,
    IntakeStatusEnum,
    IntakeStructure,
    IntakeSubmitModelRequest,
    IntakeSubmitModelResponse,
)
from common.core.intake.test_data import (
    DETAILS_CH_TRAVEL_TABLE,
    IntakeTasks,
)
from common.core.intake.utils import (
    ch_data_formatter,
    merged_orders,
    remove_clids_not_from_distribution,
    yt_data_formatter,
)
from common.pg_queries.queries import IntakeQueries
from config import conf


class IntakeEndpoints(Enum):
    SUBMIT_INTAKE = "/stats_intake/intake_task/submit/"
    GET_INTAKE_TASKS = "/stats_intake/intake_task/?data={filters}"
    GET_CHOICES_INTAKE = "/stats_intake/intake_task/order_form/"


class Intake:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        intake_task: IntakeTasks,
        lang: str | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.intake_task = intake_task
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, str]:
        return {
            "content-type": "application/json",
        }

    def get_intake_infos(self, filters: str) -> IntakeGetDataResponse:
        with allure.step(
            f"Получение списков интейков с фильтрами по фильтрам {filters}"
        ):
            return IntakeGetModelResponse(
                **self.api.get(
                    path=IntakeEndpoints.GET_INTAKE_TASKS.value.format(filters=filters),
                    additional_params=self.additional_params,
                ).json()
            ).data

    @staticmethod
    def get_yt_tables(path: str, n_latest: int) -> list[str, ...]:
        return YTClient().get_latest_n_tables(path=path, n_tables=n_latest)

    def get_daily_date_range_for_n_latest_tables(
        self,
        n_latest: int,
        exp_date_format: str = "%Y.%m.%d",
        *,
        with_tables: bool = True,
    ):
        with allure.step("Получение диапазона дат по последним трем таблицам"):
            table_names = self.get_yt_tables(
                path=self.intake_task.yt_path, n_latest=n_latest
            )
            daily_range = "{start_date}-{end_date}".format(
                start_date=datetime.strptime(
                    self._get_date_from_table_name(table_name=table_names[-1]),
                    "%Y-%m-%d",
                ).strftime(exp_date_format),
                end_date=datetime.strptime(
                    self._get_date_from_table_name(table_name=table_names[0]),
                    "%Y-%m-%d",
                ).strftime(exp_date_format),
            )
            return daily_range, table_names if with_tables else daily_range

    @staticmethod
    def get_intake_structure(**kwargs) -> IntakeSubmitModelRequest:
        path_to_file = Path(Path(__file__).parent / "base_intake_model.json")
        with Path(path_to_file).open() as intake_base_structure:
            base_structure = IntakeSubmitModelRequest(
                **json.load(intake_base_structure)
            )
        if kwargs:
            for block in base_structure.blocks[0].fields:
                if value := kwargs.get(block.param_name):
                    block.value = value
        return base_structure

    def run_intake(self, **kwargs) -> IntakeSubmitModelResponse:
        with allure.step("Запуск интейк таски"):
            return IntakeSubmitModelResponse(
                **self.api.post(
                    path=IntakeEndpoints.SUBMIT_INTAKE.value,
                    json=self.get_intake_structure(**kwargs).dict(),
                    headers=self.get_headers,
                    additional_params=self.additional_params,
                ).json()
            )

    def wait_until_intakes_completed(self, intake_list: list[IntakeStructure]) -> None:
        with allure.step(
            f"Ожидание нужно статуса для тасок {', '.join([el.intake for el in intake_list])}"
        ):
            filters = json.dumps(
                {
                    "page": 1,
                    "ids": ["=", ",".join(f"{el.id}" for el in intake_list)],
                }
            )
            result = wait_for(
                lambda: all(
                    intake.status.caption
                    in (
                        IntakeStatusEnum.COMPLETED.caption,
                        IntakeStatusEnum.ERROR.caption,
                    )
                    for intake in self.get_intake_infos(filters=filters).intakes
                ),
                timeout=850,
                step=30,
            )

            if result and not any(
                intake.status.caption == IntakeStatusEnum.ERROR.caption
                for intake in self.get_intake_infos(filters=filters).intakes
            ):
                return
            with DbClient() as db:
                ids = "".join(
                    [
                        str(el.id)
                        for el in self.get_intake_infos(filters=filters).intakes
                    ]
                )
                log = "\n".join(
                    [
                        f"task_id={el[0]} - log={el[1]}"
                        for el in db.select_all(
                            query=IntakeQueries.TRACEBACK.get_query(ids=ids)
                        )
                    ]
                )
                allure.attach(log, "log_error", allure.attachment_type.TEXT)
            raise AssertionError(
                f"Не все интейки перешли в статус {IntakeStatusEnum.COMPLETED.caption},"
                f" result -> {self.get_intake_infos(filters=filters)}"
            )

    def get_metric_id(self) -> int:
        with allure.step(f"Получение метрики {self.intake_task.metric_label}"):
            result = IntakeSubmitModelResponse(
                **self.api.get(
                    path=IntakeEndpoints.GET_CHOICES_INTAKE.value,
                    additional_params=self.additional_params,
                ).json()
            ).data
            for intake in result.blocks[0].fields:
                if intake.id == "metric":
                    for choice in intake.choices:
                        if choice.label == self.intake_task.metric_label:
                            return choice.id
            raise AssertionError(f"Не найдена метрика {self.intake_task.metric_label}")

    @staticmethod
    def _get_date_from_table_name(table_name: str) -> str:
        return table_name.split("/")[-1]

    def get_data_from_ch(self, table_name: str, **filters) -> list:
        additional_filters = get_additional_filters(**filters)
        type_stat = get_type_stat_format(ch_type_stat=self.intake_task.ch_type_stat)
        columns, pure_columns = get_str_ch_columns(ch_fields=self.intake_task.ch_fields)
        with CHClient() as ch_db:
            return [
                ch_data_formatter(self.intake_task.structure(*row))
                for row in ch_db.select_all(
                    query=IntakeQueries.DATA_FROM_CH.get_query(
                        columns=columns,
                        table_name=table_name,
                        type_stat=type_stat,
                        additional_filters=additional_filters,
                        pure_columns=pure_columns,
                    )
                )
            ]

    def check_ch_data_is_not_null(self, yt_tables: list[str, ...]) -> None:
        with CHClient() as ch_db:
            errors = []
            for table in yt_tables:
                dt = self._get_date_from_table_name(table_name=table)
                type_stat = get_type_stat_format(
                    ch_type_stat=self.intake_task.ch_type_stat
                )
                result = ch_db.get_first_value(
                    query=IntakeQueries.COUNT_STATISTICS.get_query(
                        type_stat=type_stat, dt=dt
                    )
                )
                if not result:
                    errors.append(f"Empty data in ch from {yt_tables}")
            assert not errors, errors

    def _get_yt_formatted_data(self, table):
        return [
            yt_data_formatter(el)
            for el in YTClient().read_table(
                yt_dir=table, structure=self.intake_task.structure
            )
        ]

    @staticmethod
    def _base_comparison_data(yt_data: list, ch_data: list) -> list:
        result = [el for el in yt_data if el not in ch_data]
        if our_clids := remove_clids_not_from_distribution(result):
            result.extend(our_clids)
        return result

    def compare_data_from_yt_and_ch(
        self, yt_tables: list[str], ch_table_name: str = "statistics"
    ):
        errors = []
        for table in yt_tables[::-1]:
            with allure.step(f"Сравнение данных из yt и clickhouse по таблице {table}"):
                get_ch_formatted_data = self.get_data_from_ch(
                    table_name=ch_table_name, dt=("=", f"'{table.split('/')[-1]}'")
                )
                get_yt_formatted_data = self._get_yt_formatted_data(table=table)
                base_errors = self._base_comparison_data(
                    yt_data=get_yt_formatted_data, ch_data=get_ch_formatted_data
                )
                clear_result = [
                    el
                    for el in merged_orders(base_errors)
                    if el not in get_ch_formatted_data
                ]
                if clear_result:
                    errors.extend(clear_result)
        if errors:
            raise AssertionError(f"в ch не найдено {len(errors)} элементов {errors}")

    def compare_travel_details(
        self, yt_tables: list[str, ...], ch_table_name: str = DETAILS_CH_TRAVEL_TABLE
    ):
        errors = []
        for table in yt_tables[::-1]:
            with allure.step(f"Сравнение данных из yt и clickhouse по таблице {table}"):
                get_yt_formatted_data = self._get_yt_formatted_data(table=table)
                travel_order_ids = ", ".join(
                    [f"'{el.booking_partner_id}'" for el in get_yt_formatted_data]
                )
                get_ch_formatted_data = self.get_data_from_ch(
                    table_name=ch_table_name, travel_order_id=("IN", travel_order_ids)
                )
                result = self._base_comparison_data(
                    yt_data=get_yt_formatted_data, ch_data=get_ch_formatted_data
                )
                if result:
                    errors.extend(result)
        if errors:
            raise AssertionError(f"в ch не найдено {len(errors)} элементов {errors}")
