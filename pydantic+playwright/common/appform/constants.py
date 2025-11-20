import random

from enum import Enum

from common.common.base_enums import FormType

ACCOUNT_FIELD = "account_nr"
ACCOUNT_NUM_WITH_LEN_3 = "000"
ACCOUNT_NUM_WITH_LEN_19 = "0000000000000000000"
ACCOUNT_NUM_WITH_LEN_21 = "000000000000000000000"


class PaymentPatterns(Enum):
    INDIVIDUAL_DEPOSIT = "42301%"
    INDIVIDUAL_CARD = "40817[0-9]{4}%0{0,6}%"
    INDIVIDUAL_CARD_INVALID = "40817[0-9]{4}%0{7}%"
    LEGAL = "407%"
    LEGAL_SBER = "303%"
    LEGAL_GOV = "40[5|6]%"
    LEGAL_IE = "40802%"
    CORRESPONDENT_NUM = "301%"
    CREDIT_CARD = "302%"
    INDIVIDUAL_NONRES = "408[^02|17]%"
    TERM_DEPOSIT = "4230[3|5-7]%"
    OTHER = "47422%"

    @classmethod
    def get_invalid_patterns(cls) -> list:
        return [
            cls.CORRESPONDENT_NUM,
            cls.CREDIT_CARD,
            cls.INDIVIDUAL_NONRES,
            cls.TERM_DEPOSIT,
            cls.OTHER,
        ]

    @classmethod
    def get_invalid_for_individual(cls) -> list:
        return [
            *cls.get_invalid_patterns(),
            cls.LEGAL,
            cls.LEGAL_SBER,
            cls.LEGAL_IE,
            cls.LEGAL_GOV,
        ]

    @classmethod
    def get_invalid_for_legal(cls) -> list:
        return [
            *cls.get_invalid_patterns(),
            cls.LEGAL_IE,
            cls.INDIVIDUAL_DEPOSIT,
            cls.INDIVIDUAL_CARD,
            cls.INDIVIDUAL_CARD_INVALID,
        ]

    @classmethod
    def get_invalid_for_ie(cls) -> list:
        return [
            *cls.get_invalid_patterns(),
            cls.INDIVIDUAL_DEPOSIT,
            cls.INDIVIDUAL_CARD,
            cls.INDIVIDUAL_CARD_INVALID,
            cls.LEGAL,
            cls.LEGAL_GOV,
        ]

    @classmethod
    def get_pattern_by_form_type(cls, form_type: FormType):
        patterns = []
        match form_type:
            case FormType.INDIVIDUAL | FormType.SELF_EMPLOYED:
                patterns = [cls.INDIVIDUAL_CARD, cls.INDIVIDUAL_DEPOSIT]
            case FormType.LEGAL_ENTITY:
                patterns = [cls.LEGAL, cls.LEGAL_GOV]
        return random.choice(patterns)


class CurrencyCode(Enum):
    RUB = "810"
    USD = "840"
    EURO = "978"


class LegalForm(Enum):
    LLC = 1
    JSC = 2
    PJSC = 3
    IE = 4
    OTHER = 5


class Errors(Enum):
    INCORRECT_LEN_INDIVIDUAL = (
        " Недопустимое число цифр. БИК и номер счета не соответствуют друг другу. "
        "Пожалуйста, проверьте опечатки. "
        "Укажите, пожалуйста, корректный лицевой счёт физического лица, к которому привязана "
        "дебетовая карта Укажите, пожалуйста, рублёвый счет"
    )
    INCORRECT_LEN_LEGAL = (
        " Недопустимое число цифр. БИК и номер счета не соответствуют друг другу. "
        "Пожалуйста, проверьте опечатки. "
        "Укажите, пожалуйста, корректный расчетный счет вашего юридического лица "
        "Укажите, пожалуйста, рублёвый счет"
    )
    INCORRECT_LEN_IE = (
        " Недопустимое число цифр. БИК и номер счета не соответствуют друг другу. "
        "Пожалуйста, проверьте опечатки. Введите расчетный счет ИП Укажите, пожалуйста, рублёвый счет"
    )
    INCORRECT_ACCOUNT_NUM_SHORT = (
        "БИК и номер счета не соответствуют друг другу. Пожалуйста, проверьте опечатки."
    )
    INCORRECT_ACCOUNT_NUM = (
        "БИК и номер счета не соответствуют друг другу. Пожалуйста, проверьте опечатки. "
        "Укажите, пожалуйста, рублёвый счет"
    )
    INCORRECT_ACCOUNT_NUM_IE = (
        "БИК и номер счета не соответствуют друг другу. Пожалуйста, проверьте опечатки. "
        "Введите расчетный счет ИП Укажите, пожалуйста, рублёвый счет"
    )
    ACCOUNT_NUM_WITH_CARD = (
        "Укажите, пожалуйста, корректный лицевой счёт физического лица,"
        " к которому привязана дебетовая карта"
    )
    ACCOUNT_NUM_LEGAL = (
        "Укажите, пожалуйста, корректный расчетный счет вашего юридического лица"
    )
    ACCOUNT_NUM_IE = "Введите расчетный счет ИП"
    NALOG_PERMISSIONS = "Вы не подтвердили наши права к действиям из пункта 3. Проверьте доступ ещё раз."
    ONLY_FROM_RUS = "Можно выбрать только Россию"
