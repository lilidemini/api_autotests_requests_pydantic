from enum import Enum

from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.models import TimelineState
from common.services.test_data import Service


class Timelines(Enum):
    TRIAL_TIMELINE_STATES_RU = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Добавление\nплощадки", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Подключение\nк программе", slug="place_moderated"),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Размещение\nинструмента", slug="tool_placed", view="pending"
            ),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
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
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="pending",
            ),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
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
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="finished",
            ),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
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
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="finished",
            ),
            TimelineState(
                caption="Заключение\nдоговора",
                slug="contract_concluded",
                view="pending",
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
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
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="finished",
            ),
            TimelineState(
                caption="Договор\nзаключен", slug="contract_concluded", view="finished"
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
    }
    TIMELINE_STATES_RU = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Добавление\nплощадки", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Подключение\nк программе", slug="place_moderated"),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Договор\nзаключен", slug="contract_concluded", view="finished"
            ),
            TimelineState(
                caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
            ),
            TimelineState(
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="pending",
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Договор\nзаключен", slug="contract_concluded", view="finished"
            ),
            TimelineState(
                caption="Инструмент\nразмещен", slug="tool_placed", view="finished"
            ),
            TimelineState(
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="finished",
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Заключение\nдоговора",
                slug="contract_concluded",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Программа\nподключена", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Договор\nзаключен", slug="contract_concluded", view="finished"
            ),
            TimelineState(
                caption="Размещение\nинструмента", slug="tool_placed", view="pending"
            ),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
    }
    TRIAL_TIMELINE_STATES_EN = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Adding\na platform", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Connecting\na program", slug="place_moderated"),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed", view="pending"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="pending"
            ),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="finished"
            ),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluding",
                slug="contract_concluded",
                view="pending",
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
    }
    TIMELINE_STATES_EN = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Adding\na platform", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Connecting\na program", slug="place_moderated"),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="pending"
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="finished"
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluding",
                slug="contract_concluded",
                view="pending",
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed", view="pending"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
    }
    TAXI_TIMELINE_STATES_RU = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Добавление\nплощадки", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Подключение\nк программе", slug="place_moderated"),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Площадка\nдобавлена", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Подключение\nк программе",
                slug="place_moderated",
                view="pending",
            ),
            TimelineState(caption="Размещение\nинструмента", slug="tool_placed"),
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Заключение\nдоговора", slug="contract_concluded"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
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
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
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
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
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
            TimelineState(
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="finished",
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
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
            TimelineState(caption="Целевые действия\nаудитории", slug="audi_actions"),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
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
            TimelineState(
                caption="Целевые действия\nаудитории",
                slug="audi_actions",
                view="pending",
            ),
            TimelineState(caption="Ваша первая выплата", slug="payment", view="wallet"),
        ],
    }
    TAXI_TIMELINE_STATES_EN = {
        TimelineStatus.PLACE_ADDED: [
            TimelineState(
                caption="Adding\na platform", slug="added_platform", view="pending"
            ),
            TimelineState(caption="Connecting\na program", slug="place_moderated"),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CONFIRMED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PROGRAMS_CONNECTED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Connecting\na program", slug="place_moderated", view="pending"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.PLACE_CHECKED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplacing", slug="tool_placed", view="pending"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.TOOL_PLACED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(caption="Contract\nconcluding", slug="contract_concluded"),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.AUDI_ACTIONS: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="finished"
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.SIGNUP_FORM_FILLED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Contract\nconcluding",
                slug="contract_concluded",
                view="pending",
            ),
            TimelineState(caption="Target audience\nactions", slug="audi_actions"),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
        TimelineStatus.CONTRACT_CONCLUDED: [
            TimelineState(
                caption="Platform\nadded", slug="added_platform", view="finished"
            ),
            TimelineState(
                caption="Program\nconnected", slug="place_moderated", view="finished"
            ),
            TimelineState(caption="Tool\nplaced", slug="tool_placed", view="finished"),
            TimelineState(
                caption="Contract\nconcluded",
                slug="contract_concluded",
                view="finished",
            ),
            TimelineState(
                caption="Target audience\nactions", slug="audi_actions", view="pending"
            ),
            TimelineState(caption="First payment", slug="payment", view="wallet"),
        ],
    }

    @classmethod
    def get_timeline_states(cls, service: Service, lang: str) -> dict:
        if service == Service.TAXI:
            timeline = "TAXI_TIMELINE_STATES"
        else:
            timeline = (
                "TRIAL_TIMELINE_STATES"
                if service.is_trial(service)
                else "TIMELINE_STATES"
            )
        return cls[f"{timeline}_{lang.upper()}"].value
