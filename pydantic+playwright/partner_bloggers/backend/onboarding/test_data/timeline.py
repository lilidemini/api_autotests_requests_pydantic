from enum import Enum

from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.models import TimelineState


class Timelines(Enum):
    PLACE_ADDED = [
        TimelineState(
            caption="Добавление\nплощадки", slug="added_platform", view="pending"
        ),
        TimelineState(caption="Подключение\nк программе", slug="place_moderated"),
        TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
        TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
        TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    PLACE_CONFIRMED = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Подключение\nк программе",
            slug="place_moderated",
            view="pending",
        ),
        TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
        TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    PLACE_CHECKED = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Размещение\nинструмента", slug="tool_placed", view="pending"
        ),
        TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    TOOL_PLACED = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    AUDI_ACTIONS = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    TARGET_ACTIONS_TRIAL = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(
            caption="Договор\nзаключен", slug="contract_concluded", view="finished"
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    TARGET_ACTIONS = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    SIGNUP_FORM_FILLED = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(
            caption="Заключение\nдоговора",
            slug="contract_concluded",
            view="pending",
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    CONTRACT_CONCLUDED_TRIAL = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(
            caption="Договор\nзаключен",
            slug="contract_concluded",
            view="finished",
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    CONTRACT_CONCLUDED = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    FIRST_PAYMENT_TRIAL = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(
            caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
        ),
        TimelineState(
            caption="Договор\nзаключен",
            slug="contract_concluded",
            view="finished",
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]
    FIRST_PAYMENT = [
        TimelineState(
            caption="Площадка\nдобавлена", slug="added_platform", view="finished"
        ),
        TimelineState(
            caption="Программа\nподключена", slug="place_moderated", view="finished"
        ),
        TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
    ]

    @classmethod
    def get_timeline_state(
        cls, step: TimelineStatus, *, is_trial: bool | None = None
    ) -> list:
        return cls[f"{step.name}_TRIAL"].value if is_trial else cls[step.name].value
