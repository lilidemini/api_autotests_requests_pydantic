AGREEMENT_IF_RESIDENT = {
    True: "https://yandex.ru/legal/distribution_agreement/",
    False: "https://yandex.com/legal/distribution_agreement/",
}


class ContractsTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "top_header": "Основное",
                "header": "Договоры",
                "terminate": "Расторгнуть договор",
                "terminate_text": "Здравствуйте! Я хочу расторгнуть договор {contract_id} c сервисом {service}",
                "reopen": "Заключить договор повторно",
                "reopen_text": "Здравствуйте! Я хочу повторно заключить договор с сервисом {service}",
                "payment_details": "Платёжные реквизиты",
                "show_details": "Показать реквизиты",
                "add_payment_account": "Добавить расчетный счет",
                "payment_account": " ••• {numbers}",
            },
            "en": {
                "top_header": "Main",
                "header": "Contracts",
                "terminate": "Terminate contract",
                "terminate_text": "Hello! I want to terminate the contract {contract_id} with service {service}",
                "reopen": "Re-conclude the contract",
                "reopen_text": "Hello! I want to re-conclude the contract with {service}",
                "payment_details": "Payment details",
                "show_details": "Show account details",
                "add_payment_account": "Add current account",
                "payment_account": " ••• {numbers}",
            },
        }[lang.lower()]


class ContractRowTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "number_separator": "от",
                "terminated_separator": "с",
                "download": "Скачать",
                "view_agreement": "Посмотреть договор",
                "self_employed_options": [
                    "Посмотреть договор",
                    "Скачать доп. соглашения",
                    "Расторгнуть договор",
                ],
                "not_self_employed_options": [
                    "Посмотреть договор",
                    "Расторгнуть договор",
                ],
                "terminated_options": [
                    "Посмотреть договор",
                    "Заключить договор повторно",
                ],
                "self_employed_status": "Вы работаете по этому договору как самозанятый",
                "self_employed_finance_status": "Вы работаете по этому договору как самозанятый",
                "terminate_contract": "Здравствуйте! Я хочу расторгнуть договор {contract_id} c сервисом {service}",
            },
            "en": {
                "number_separator": "from",
                "terminated_separator": "from",
                "download": "Download",
                "view_agreement": "View agreement",
                "self_employed_options": [
                    "View agreement",
                    "Download add. agreements",
                    "Terminate contract",
                ],
                "not_self_employed_options": ["View agreement", "Terminate contract"],
                "terminated_options": ["View agreement", "Re-conclude the contract"],
                "self_employed_status": "You work under this contract as a self-employed person",
                "self_employed_finance_status": "You are working under this contract as a self-employed individual",
            },
        }[lang.lower()]
