WRONG_ACCOUNT_VALUE = "0000000000"


class NewPaymentTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "header": "Новый способ выплаты вознаграждения",
                "buttons": ["Сохранить", "Отменить"],
                "checkbox": "Установить в качестве основного способа выплаты вознаграждения",
                "checkbox_hint": "Следующая выплата партнерского вознаграждения будет перечислена на этот кошелёк",
                "payment": {
                    "fields": [
                        "БИК",
                        "Название банка",
                        "Корреспондентский счет",
                        "Номер счёта",
                    ],
                    "required_fields": ["БИК", "Номер счёта"],
                    "errors": {
                        "БИК": "Не удается найти банк по БИК.",
                        "Номер счёта": "Недопустимое число цифр.",
                    },
                },
                "bank_account": {
                    "options_title": "Тип банковского счета",
                    "options": ["IBAN", "Расчетный счет"],
                    "first_fields": ["IBAN", "SWIFT", "Название банка"],
                    "second_fields": ["Расчетный счет", "SWIFT", "Название банка"],
                    "required_fields": ["IBAN", "SWIFT"],
                    "errors": {
                        "IBAN": "Некорректный IBAN.",
                        "SWIFT": "Некорректный SWIFT-код. Российские банки запрещены для нерезидентов",
                    },
                },
                "required_field_error": "Обязательное поле.",
            },
            "en": {
                "header": "New payment method",
                "buttons": ["Save", "Cancel"],
                "checkbox": "Set as the main method of payment of reward",
                "checkbox_hint": "The next payment of the partner reward will be transferred to this wallet",
                "payment": {
                    "fields": [
                        "BIC",
                        "Bank name",
                        "Correspondent account",
                        "Account number",
                    ],
                    "required_fields": ["BIC", "Account number"],
                    "errors": {
                        "BIC": "Couldn't find the bank by the BIC.",
                        "Account number": "Invalid number length.",
                    },
                },
                "bank_account": {
                    "options_title": "Bank account type",
                    "options": ["IBAN", "Account"],
                    "first_fields": ["IBAN", "SWIFT", "Bank name"],
                    "second_fields": ["Bank account", "SWIFT", "Bank name"],
                    "required_fields": ["IBAN", "SWIFT"],
                    "errors": {
                        "IBAN": "Invalid IBAN.",
                        "SWIFT": "Invalid SWIFT code. Non-residents can't use Russian banks",
                    },
                },
                "required_field_error": "The field is required.",
            },
        }[lang.lower()]
