from copy import deepcopy
from enum import Enum

from common.statistics.models import (
    BlockModel,
    ChoiceModel,
    FilterModel,
    ShowIfModel,
    TabModel,
)
from psycopg2.extras import RealDictRow


class ExpectedFilters(Enum):
    FIXED_PERIOD = FilterModel(
        id="fixed_period",
        type="switch",
        label="",
        value="5",
        group=1,
        choices=[
            ChoiceModel(id="12", label="30 дней", slug="days_30"),
            ChoiceModel(id="13", label="90 дней", slug="days_90"),
            ChoiceModel(id="5", label="Этот месяц", slug="month"),
            ChoiceModel(id="6", label="Этот год", slug="year"),
            ChoiceModel(id="1", label="Сегодня", slug="today"),
            ChoiceModel(id="2", label="Вчера", slug="yesterday"),
            ChoiceModel(id="7", label="Прошлый месяц", slug="last_month"),
            ChoiceModel(id="8", label="Прошлый квартал", slug="last_quarter"),
            ChoiceModel(id="9", label="Прошлый год", slug="last_year"),
            ChoiceModel(id="10", label="7 дней", slug="days_7"),
            ChoiceModel(id="11", label="10 дней", slug="days_10"),
            ChoiceModel(id="14", label="180 дней", slug="days_180"),
            ChoiceModel(id="15", label="365 дней", slug="days_365"),
        ],
    )
    PERIOD = FilterModel(
        id="period",
        type="multidaterange",
        label="",
        group=1,
    )
    COMPARE_PERIOD = FilterModel(
        id="compare_period",
        type="comparewithprevious",
        label="",
        group=1,
    )
    DETALIZATION = FilterModel(
        id="detalization",
        type="select",
        label="",
        value="1",
        choices=[
            ChoiceModel(id="1", label="По дням", slug="by_days"),
            ChoiceModel(id="2", label="По неделям", slug="by_weeks"),
            ChoiceModel(id="3", label="По месяцам", slug="by_months"),
            ChoiceModel(id="4", label="По кварталам", slug="by_quarters"),
            ChoiceModel(id="5", label="По годам", slug="by_years"),
            ChoiceModel(id="6", label="Без детализации", slug="without_detalization"),
        ],
        group=1,
    )
    PROGRAM = FilterModel(
        id="default_field_pack_service_id",
        type="select",
        label="Программа",
        hint="Нажмите здесь для построения отчета по конкретной программе",
        value="1",
        choices=[],
        group=0,
    )
    PLACES = FilterModel(
        id="default_field_pack_domain",
        type="multiselect",
        label="Площадка",
        placeholder="Все площадки",
        value=[],
        choices=[],
        group=2,
    )
    CONTRACT = FilterModel(
        id="default_field_external_id_parent",
        type="select",
        label="Договор",
        value="-1",
        choices=[ChoiceModel(id="-1", label="Все")],
        group=2,
    )
    GROUP_BY = FilterModel(
        id="group_by",
        type="select",
        label="Группировка",
        value="1",
        choices=[
            ChoiceModel(id="1", label="Без группировки", slug="no_group"),
            ChoiceModel(id="3", label="По площадкам", slug="by_place"),
        ],
        group=2,
    )
    INSTRUMENTS = FilterModel(
        id="default_field_clid_type_id",
        type="select",
        label="Инструмент",
        small_hint="(Тип CLID-а)",
        value="-1",
        choices=[ChoiceModel(id="-1", label="Все")],
        group=2,
    )
    CLID = FilterModel(
        id="default_field_clid",
        type="multiselect",
        label="CLID",
        placeholder="000000",
        hint="Персональный идентификатор трафика, присваиваемый площадке",
        value=[],
        choices=[],
        group=2,
    )
    VID = FilterModel(
        id="default_field_vid",
        type="multistring",
        label="VID",
        placeholder="000000",
        hint="Метка в виде буквенного или числового обозначения, которую можно присвоить каждому созданному "
        "инструменту, чтобы отслеживать статистику отдельно по нему или по группе инструментов с одним"
        " идентификатором",
        group=2,
    )
    PROMOCODE = FilterModel(
        id="default_field_promocode",
        type="multistring",
        label="Промокод",
        placeholder="ХХХХХХХХХ-AF",
        group=2,
        show_if=ShowIfModel(field="default_field_clid_type_id", values=[]),
    )

    @classmethod
    def get_base_filters(cls):
        return [
            cls.FIXED_PERIOD.value,
            cls.PERIOD.value,
            cls.COMPARE_PERIOD.value,
            cls.DETALIZATION.value,
        ]

    @classmethod
    def get_all_programs_filters(cls):
        return deepcopy(
            [
                cls.PROGRAM.value,
                cls.PLACES.value,
                cls.CONTRACT.value,
                cls.GROUP_BY.value,
            ]
        )

    @classmethod
    def get_program_filters(cls):
        return deepcopy(
            [
                cls.PROGRAM.value,
                cls.PLACES.value,
                cls.INSTRUMENTS.value,
                cls.GROUP_BY.value,
                cls.CLID.value,
                cls.VID.value,
            ]
        )


class ChoiceModels(Enum):
    ALL_PROGRAMS = ChoiceModel(id="-1", label="Все программы")
    BY_PROGRAM = ChoiceModel(id="2", label="По программам", slug="by_program")
    CLID = ChoiceModel(
        id="",
        label="",
        show_if=ShowIfModel(field=ExpectedFilters.INSTRUMENTS.value.id, values=["-1"]),
    )

    @classmethod
    def get_clid_choice_model(cls, clid_info: RealDictRow):
        model = deepcopy(cls.CLID.value)
        model.id = str(clid_info.get("clid"))
        model.label = str(clid_info.get("clid"))
        model.show_if.values.append(str(clid_info.get("clid_type_id")))
        return model


class ExpectedTabs(Enum):
    MARKET = [
        TabModel(
            name="Вознаграждение",
            slug="market_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="market_chart_reward", type=1
                ),
                BlockModel(
                    label="Потенциальное вознаграждение за созданные заказы",
                    preset_slug="market_chart_potential_reward",
                    type=1,
                ),
                BlockModel(
                    label="Вознаграждение",
                    preset_slug="market_table_reward_container",
                    type=3,
                ),
            ],
        ),
        TabModel(
            name="Заказы",
            slug="market_orders",
            blocks=[
                BlockModel(
                    label="Визиты на Маркет и Созданные заказы",
                    preset_slug="market_chart_created_orders",
                    type=1,
                ),
                BlockModel(
                    label="Рейтинги", preset_slug="market_orders_rating_chart", type=4
                ),
                BlockModel(
                    label="Оплачиваемые заказы на Маркете",
                    preset_slug="market_chart_approved_orders",
                    type=1,
                ),
                BlockModel(
                    label="Заказы", preset_slug="market_table_orders_container", type=3
                ),
            ],
        ),
        TabModel(
            name="Эффективность виджетов",
            slug="market_widget_efficiency",
            blocks=[
                BlockModel(
                    label="Эффективность виджетов",
                    preset_slug="market_chart_widget_efficiency",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="market_table_widget_efficiency",
                    type=2,
                ),
            ],
        ),
        TabModel(
            name="Активации",
            slug="market_activations",
            blocks=[
                BlockModel(
                    label="Активации",
                    preset_slug="market_chart_activations",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="market_table_activations",
                    type=2,
                ),
            ],
        ),
    ]
    MARKET_FOR_RETAILERS = [
        TabModel(
            name="Вознаграждение",
            slug="market_for_retailers_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение",
                    preset_slug="market_for_retailers_chart_reward",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="market_for_retailers_table_reward",
                    type=2,
                ),
            ],
        ),
        TabModel(
            name="Рефералы (Я.Маркет для продавцов)",
            slug="market_for_retailers_referrals",
            blocks=[
                BlockModel(
                    label="Рефералы (Я.Маркет для продавцов)",
                    preset_slug="market_for_retailers_chart_referrals",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="market_for_retailers_table_referrals",
                    type=2,
                ),
            ],
        ),
    ]
    MARKET_FOR_BUSINESS = [
        TabModel(
            name="Вознаграждение",
            slug="market_for_business_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение",
                    preset_slug="market_for_business_chart_reward",
                    type=1,
                ),
                BlockModel(
                    label="Потенциальное вознаграждение за созданные заказы",
                    preset_slug="market_for_business_chart_potential_reward",
                    type=1,
                ),
                BlockModel(
                    label="Вознаграждение",
                    preset_slug="market_for_business_table_reward_container",
                    type=3,
                ),
            ],
        ),
        TabModel(
            name="Заказы",
            slug="market_for_business_orders",
            blocks=[
                BlockModel(
                    label="Созданные заказы",
                    preset_slug="market_for_business_chart_created_orders",
                    type=1,
                ),
                BlockModel(
                    label="Рейтинги",
                    preset_slug="market_for_business_orders_rating_chart",
                    type=4,
                ),
                BlockModel(
                    label="Оплачиваемые заказы на Маркете",
                    preset_slug="market_for_business_chart_approved_orders",
                    type=1,
                ),
                BlockModel(
                    label="Заказы",
                    preset_slug="market_for_business_table_orders_container",
                    type=3,
                ),
            ],
        ),
    ]
    TRAVEL = [
        TabModel(
            name="Вознаграждение",
            slug="travel_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="travel_chart_reward", type=1
                ),
                BlockModel(
                    label="Детализация", preset_slug="travel_table_reward", type=2
                ),
            ],
        ),
        TabModel(
            name="Бронирование отелей",
            slug="travel_hotel",
            blocks=[
                BlockModel(
                    label="Визиты и созданные бронирования",
                    preset_slug="travel_chart_hotel_created",
                    type=1,
                ),
                BlockModel(
                    label="Подтвержденные бронирования",
                    preset_slug="travel_chart_hotel_approved",
                    type=1,
                ),
                BlockModel(
                    label="Бронирование отелей",
                    preset_slug="travel_table_hotel_container",
                    type=3,
                ),
            ],
        ),
        TabModel(
            name="Покупка ЖД-билета",
            slug="travel_train",
            blocks=[
                BlockModel(
                    label="Визиты и созданные покупки",
                    preset_slug="travel_chart_train_created",
                    type=1,
                ),
                BlockModel(
                    label="Подтвержденные покупки",
                    preset_slug="travel_chart_train_approved",
                    type=1,
                ),
                BlockModel(
                    label="Покупка ЖД-билета",
                    preset_slug="travel_table_train_container",
                    type=3,
                ),
            ],
        ),
        TabModel(
            name="Покупка авиабилета",
            slug="travel_avia",
            blocks=[
                BlockModel(
                    label="Визиты и созданные покупки",
                    preset_slug="travel_chart_avia_created",
                    type=1,
                ),
                BlockModel(
                    label="Подтвержденные покупки",
                    preset_slug="travel_chart_avia_approved",
                    type=1,
                ),
                BlockModel(
                    label="Покупка авиабилета",
                    preset_slug="travel_table_avia_container",
                    type=3,
                ),
            ],
        ),
    ]
    CORP_BROWSER = [
        TabModel(
            name="Вознаграждение",
            slug="corp_browser_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение за установки",
                    preset_slug="corp_browser_chart_reward",
                    type=1,
                ),
                BlockModel(
                    label="Вознаграждение за установки",
                    preset_slug="corp_browser_table_reward",
                    type=2,
                ),
            ],
        ),
        TabModel(
            name="Установки",
            slug="corp_browser_setups",
            blocks=[
                BlockModel(
                    label="Установки", preset_slug="corp_browser_chart_setups", type=1
                ),
                BlockModel(
                    label="Установки", preset_slug="corp_browser_table_setups", type=2
                ),
            ],
        ),
    ]
    BUSINESS = [
        TabModel(
            name="Вознаграждение",
            slug="business_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="business_chart_reward", type=1
                ),
                BlockModel(
                    label="Детализация", preset_slug="business_table_reward", type=2
                ),
            ],
        ),
        TabModel(
            name="Открутки Яндекс Бизнес",
            slug="business_revenue",
            blocks=[
                BlockModel(
                    label="Открутки Яндекс Бизнес",
                    preset_slug="business_chart_revenue",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="business_table_revenue_container",
                    type=3,
                ),
            ],
        ),
        TabModel(
            name="Новые клиенты Бизнеса",
            slug="business_new_clients",
            blocks=[
                BlockModel(
                    label="Новые клиенты Бизнеса",
                    preset_slug="business_new_clients_chart",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="business_new_clients_table",
                    type=2,
                ),
            ],
        ),
    ]
    GAMES = [
        TabModel(
            name="Вознаграждение",
            slug="games_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="games_chart_reward", type=1
                ),
                BlockModel(
                    label="Детализация", preset_slug="games_table_reward", type=2
                ),
            ],
        ),
        TabModel(
            name="Игры покупки и реклама",
            slug="games_advertising_and_ingame_purchases",
            blocks=[
                BlockModel(
                    label="Игры покупки и реклама",
                    preset_slug="games_chart_advertising_and_ingame_purchases",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="games_table_advertising_and_ingame_purchases",
                    type=2,
                ),
            ],
        ),
    ]
    TAXI = [
        TabModel(
            name="Вознаграждение",
            slug="taxi_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="taxi_chart_reward", type=1
                ),
                BlockModel(
                    label="Детализация", preset_slug="taxi_table_reward", type=2
                ),
            ],
        ),
        TabModel(
            name="Первые поездки",
            slug="taxi_first_rides",
            blocks=[
                BlockModel(
                    label="Первые поездки", preset_slug="taxi_chart_first_rides", type=1
                ),
                BlockModel(
                    label="Детализация", preset_slug="taxi_table_first_rides", type=2
                ),
            ],
        ),
        TabModel(
            name="Поездки",
            slug="taxi_rides",
            blocks=[
                BlockModel(label="Поездки", preset_slug="main_chart_rides", type=1),
                BlockModel(label="Детализация", preset_slug="main_table_rides", type=2),
            ],
        ),
        TabModel(
            name="Активации и установки приложения",
            slug="taxi_activations_and_setups",
            blocks=[
                BlockModel(
                    label="Активации и установки приложения",
                    preset_slug="main_chart_activations_and_setups",
                    type=1,
                ),
                BlockModel(
                    label="Детализация",
                    preset_slug="main_table_activations_and_setups",
                    type=2,
                ),
            ],
        ),
    ]
    EDA = [
        TabModel(
            name="Вознаграждение",
            slug="eda_reward",
            blocks=[
                BlockModel(
                    label="Вознаграждение", preset_slug="eda_chart_reward", type=1
                ),
                BlockModel(
                    label="Вознаграждение", preset_slug="eda_table_reward", type=2
                ),
            ],
        ),
        TabModel(
            name="Заказы",
            slug="eda_orders",
            blocks=[
                BlockModel(label="Заказы", preset_slug="eda_chart_orders", type=1),
                BlockModel(label="Заказы", preset_slug="eda_table_orders", type=2),
            ],
        ),
    ]

    @classmethod
    def get_tabs_info(cls):
        return [tab for tab in cls if tab != cls.MARKET_FOR_BUSINESS]

    @classmethod
    def get_tab(cls, name):
        return next(tab for tab in cls if tab.name == name)
