class TaxiLinksWidgetTestData:
    def __init__(self, lang: str) -> None:
        self.i18n = {
            "ru": {
                "title": "Генератор ссылки на установку приложения Яндекс Go",
            },
            "en": {
                "title": "Генератор ссылки на установку приложения Яндекс Go",
            },
        }[lang.lower()]
