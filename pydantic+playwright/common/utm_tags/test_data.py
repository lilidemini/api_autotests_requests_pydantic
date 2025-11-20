from enum import Enum


class UtmTag(Enum):
    SERVICE = "utm_service"
    SOURCE = "utm_source"
    MEDIUM = "utm_medium"
    CAMPAIGN = "utm_campaign"
    CONTENT = "utm_content"
    TERM = "utm_term"
    YCLID = "yclid"

    @classmethod
    def get_custom_tags(cls):
        return [tag for tag in cls if tag != cls.SERVICE]
