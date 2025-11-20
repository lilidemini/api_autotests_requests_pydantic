class SideBarTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "settings_header": "Настройки",
                "settings": [
                    "Рекламные и информационные рассылки",
                    "Уведомления о статусе площадок",
                    "Сглаженный тип линий на графиках",
                ],
                "self_employed_fields": [
                    "Электронная почта",
                    "Имя",
                    "Фамилия",
                    "Отчество",
                    "Тип сотрудничества",
                    "Налоговый резидент",
                    "ИНН",
                ],
                "not_self_employed_fields": {
                    1: [
                        "Электронная почта",
                        "Название",
                        "Тип сотрудничества",
                        "Налоговый резидент",
                        "ИНН",
                    ],
                    None: [
                        "Электронная почта",
                        "Название",
                        "Тип сотрудничества",
                        "Налоговый резидент",
                        "Регистрационный номер",
                    ],
                },
                "add_payment_method": "Добавить способ",
                "np_npd_labels": [
                    "Бонус на оплату налога",
                    "Состояние лицевого счета самозанятого в налоговой — переплаты или задолженности",
                    "Состояние счета",
                ],
                "vat_rate": {
                    "labels": [
                        "Текущая налоговая ставка",
                        "Ставку можно поменять до окончания расчетного месяца. Например, "
                        "если сейчас 31 января, то ставку можно поменять на январь. "
                        "Если 1 февраля, то уже только на февраль",
                    ],
                    "options": ["Не облагается НДС", "5%", "7%", "20%"],
                },
            },
            "en": {
                "settings_header": "Settings",
                "settings": [
                    "Promotional and informational newsletters",
                    "Notifications about the status of places",
                    "Smoothed lines on charts",
                ],
                "self_employed_fields": [
                    "Email",
                    "First name",
                    "Last name",
                    "Patronymic",
                    "Cooperation type",
                    "Tax resident",
                    "TIN",
                ],
                "not_self_employed_fields": {
                    1: [
                        "Email",
                        "Name",
                        "Cooperation type",
                        "Tax resident",
                        "TIN",
                    ],
                    None: [
                        "Email",
                        "Name",
                        "Cooperation type",
                        "Tax resident",
                        "Number of registration",
                    ],
                },
                "add_payment_method": "Add method",
                "np_npd_labels": [
                    "Tax payment bonus",
                    "Status of a self–employed person’s personal tax account — overpayments or arrears",
                    "Account balance",
                ],
                "vat_rate": {
                    "labels": [
                        "Current tax rate",
                        "You can change the rate before the end of the billing month. For example, "
                        "if it is January 31, you can change the rate for January. "
                        "If it is February 1, it can only be changed to February",
                    ],
                    "options": ["Not subject to VAT", "5%", "7%", "20%"],
                },
            },
        }[lang.lower()]


class PaymentDetailsTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "title": "Способ выплаты вознаграждения",
                "account": "Счёт в",
                "payment_num": "Расчетный счет",
                "show_payment_details": "Показать реквизиты",
                "payment_details": {
                    None: ["SWIFT", "Bank name"],
                    1: [
                        "БИК",
                        "Название банка",
                        "Корреспондентский счет",
                        "Номер счёта",
                    ],
                    2: ["Идентифицированный кошелёк"],
                },
                "add_payment_method": "Добавить способ",
            },
            "en": {
                "title": "Remuneration payment method",
                "account": "Account in",
                "payment_num": "Bank account",
                "show_payment_details": "Show account details",
                "payment_details": {
                    None: ["SWIFT", "Bank name"],
                    1: ["BIC", "Bank name", "Correspondent account", "Account number"],
                    2: ["Identified wallet"],
                },
                "add_payment_method": "Add method",
            },
        }[lang.lower()]
