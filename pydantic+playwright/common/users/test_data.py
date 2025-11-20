from enum import Enum

from common.common.base_models import PassportUserStructure

FAKE = "fake"


def get_read_only_user(user: dict[str, str]) -> PassportUserStructure:
    return PassportUserStructure(
        login=user["login"],
        password=user["password"],
        firstname=FAKE,
        lastname=FAKE,
        language="",
        country="",
        tags=[""],
        tus_consumer="empty",
        env="production",
        uid=None,
    )


def get_fake_login_user(fake_login: str) -> PassportUserStructure:
    return PassportUserStructure(
        login=fake_login,
        password=FAKE,
        firstname=FAKE,
        lastname=FAKE,
        language="",
        country="",
        tags=[""],
        tus_consumer="empty",
        env="production",
        uid=None,
    )


class VatRate(Enum):
    NO_VAT = 4
    PERSENT_5 = 6
    PERSENT_7 = 7
    PERSENT_20 = 3

    @classmethod
    def get_vat_rates(cls):
        return list(cls)
