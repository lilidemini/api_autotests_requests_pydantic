class OrdWidgetTestData:
    def __init__(self, lang: str) -> None:
        self.test_data = {
            "inn": "526317984689",
        }

        self.i18n = {
            "ru": {
                "select_your_citizenship": "Выберите страну гражданства",
                "russia": "Россия",
                "individual": "Физическое лицо, в том числе самозанятые",
                "continue": "Продолжить",
                "adv_object_description": "Описание объекта рекламирования",
                "you_need_to_add_text_or_media_of_creative": "Нужно добавить текст и/или медиаданные креатива",
                "add_creative_text": "Добавить текст креатива",
            },
            "en": {
                "select_your_citizenship": "Select your country of\u00A0citizenship",
                "russia": "Russia",
                "individual": "Individual, including self-employed",
                "continue": "Continue",
                "adv_object_description": "Description of\u00A0the advertising object",
                "you_need_to_add_text_or_media_of_creative": "You need to add text and/or media data of the creative",
                "add_creative_text": "Add creative text",
            },
        }[lang.lower()]
