import random

from enum import Enum

import allure

from common.contract.models import ContractStatus
from common.services.test_data import Service


class ContractsStatus(Enum):
    ACTIVE = "active"
    TERMINATED = "terminated"

    @classmethod
    def get_statuses(cls):
        return list(cls)


class Residency(Enum):
    RESIDENT = True
    NON_RESIDENT = False

    @classmethod
    def get_options(cls):
        return list(cls)


class PaymentDetailsTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "bank_account": {
                    "БИК": "bank_id",
                    "Корреспондентский счет": "correspondentaccount",
                    "Название банка": "name",
                    "Расчетный счет": "account_nr",
                },
                "umoney_account": {
                    "Кошелёк ЮMoney": "account_nr",
                },
                "BIC": {
                    "Cчет банка-получателя в банке-корреспонденте": "beneficiary_bank_nr_in_cor",
                    "SWIFT": "swift_code",
                    "БИК банка-корреспондента": "bik_of_correspondent_bank",
                    "Название банка": "bank_name",
                    "Название счета": "account_name",
                    "Тип банковского счета": "caption_ru",
                },
                "extra_bic_param": "caption_ru",
                "currency_title": "Валюта",
                "currency": "cur_ru",
                "active_status": ContractStatus(caption="Действует", slug="active"),
                "terminated_status": ContractStatus(
                    caption="Расторгнут", slug="terminated"
                ),
            },
            "en": {
                "bank_account": {
                    "BIC": "bank_id",
                    "Correspondent account": "correspondentaccount",
                    "Bank name": "name",
                    "Bank account": "account_nr",
                },
                "umoney_account": {
                    "YooMoney wallet": "account_nr",
                },
                "BIC": {
                    "Cчет банка-получателя в банке-корреспонденте": "beneficiary_bank_nr_in_cor",
                    "SWIFT": "swift_code",
                    "БИК банка-корреспондента": "bik_of_correspondent_bank",
                    "Bank name": "bank_name",
                    "Account name": "account_name",
                    "Bank account type": "caption_en",
                },
                "currency_title": "Currency",
                "currency": "cur_en",
                "extra_bic_param": "caption_en",
                "active_status": ContractStatus(caption="Active", slug="active"),
                "terminated_status": ContractStatus(
                    caption="Terminated", slug="terminated"
                ),
            },
        }[lang.lower()]


def service_to_contract_program(service: Service) -> str:
    return {
        Service.GAMES: "Игры.Реклама",
    }[service]


@allure.step("Заполнение типа оплаты")
def modify_contract_fields(form_data, service: Service):
    fields = form_data.blocks[0].fields
    info = [
        field for field in fields if field.label == service_to_contract_program(service)
    ]
    partner_share = [
        field for field in info[0].value if field.label == "Фиксированная доля партнера"
    ]
    assert partner_share, "Фиксированная доля партнера не найдена"
    partner_share = next(iter(partner_share))
    partner_share.value = str(random.randint(0, 100))

    payment = [field for field in info[0].value if field.label == "Шкала выплат"]
    assert payment, "Шкала выплат не найдена"
    payment = next(iter(payment))
    payment.value = 1

    platform = [field for field in fields if field.label == "Платформа"]
    assert platform, "Платформа не найдена"
    platform = next(iter(platform))
    platform.value = 1
