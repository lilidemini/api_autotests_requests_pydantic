AGREEMENT_LINKS = [
    (
        "Пользовательское соглашение",
        "https://yandex.ru/legal/distribution_interface/?utm_source=yandex&utm_medium=di_reg",
    ),
    (
        "Соглашение о порядке распространения продуктов Яндекса в тестовом режиме",
        "https://yandex.ru/legal/distribution_test_agreement/",
    ),
]


class PartnerBloggersRegistrationTestData:
    def __init__(self):
        self.test_data = dict(
            title="Монетизируем ваш контент",
            input_placeholder="vk.com/yandex.market",
            caption="Канал должен иметь больше 1000 подписчиков и быть активным",
            button_email_dropdown="Почта для уведомлений",
            signup_button="Добавить канал",
            agreement_text=(
                "Продолжая, вы принимаете наше Пользовательское соглашение и "
                "Соглашение о порядке распространения продуктов Яндекса в тестовом режиме "
                "и подтверждаете создание для вас уникальных идентификаторов пакета "
                "дистрибуции «Предложения внешних рекламодателей»"
            ),
            agreement_links_texts=AGREEMENT_LINKS,
            text_error="Обязательное поле",
        )
