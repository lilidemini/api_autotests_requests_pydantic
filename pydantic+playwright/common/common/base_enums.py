from enum import (
    IntEnum,
    StrEnum,
)


class Site(IntEnum):
    DI = 1
    PB = 2


class Environment:
    test_di = "test_di"
    autotest_di = "autotest_di"
    test_pb = "test_pb"
    autotest_pb = "autotest_pb"
    dev_di = "dev_di"
    dev_pb = "dev_pb"
    beta_di = "beta_di"
    beta_pb = "beta_pb"


class FormType(IntEnum):
    INDIVIDUAL = 6
    INDIVIDUAL_NON_RES = 11
    LEGAL_ENTITY = 7
    LEGAL_ENTITY_NON_RES = 12
    SELF_EMPLOYED = 46

    @classmethod
    def get_type_by_form_types_data(cls, form_types_data):
        name = form_types_data.name.split("_")
        name.pop()
        return next(_type for _type in cls if _type.name == "_".join(name))


class UrlPath(StrEnum):
    PARTNER_BLOGGERS = "partner-bloggers"
    DISTRIBUTION = "distribution"


class ClidType(IntEnum):
    DESKTOP_SEARCH_FORM = 100001
    DESKTOP_LINKS = 100057
    DESKTOP_MOBILE_APP_LINKS = 100059
    TAXI_LINK_APP = 100036


class Condition(StrEnum):
    EQUAL = "="
    NOT_EQUAL = "!="


class StatusMessages(StrEnum):
    NOT_FOUND = "Not Found"


class FeatureFlag(StrEnum):
    SYNC_OWNERSHIP = "sync_ownership"


class Platform(StrEnum):
    DESKTOP = "DESKTOP"
    MOBILE = "MOBILE"
