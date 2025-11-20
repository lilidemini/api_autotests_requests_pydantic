from enum import StrEnum, Enum


class StickyLocation(StrEnum):
    UPPER = 'upper'
    BOTTOM = 'bottom'
    RIGHT = 'right'


class MobileOrientation(StrEnum):
    PORTRAIT = 'portrait'
    LANDSCAPE = 'landscape'


class AgeRating(Enum):
    RATING_18_PLUS = 18
    RATING_16_PLUS = 16
    RATING_12_PLUS = 12
    RATING_6_PLUS = 6
    RATING_0_PLUS = 0


INTERNATIONAL_ANIMALS_GEO = [181, 983, 10095, 10532, 118, 10540, 96, 204, 124, 205, 102]  # страны доступные в Animals
INTERNATIONAL_ES_GEO = [
    113,
    114,
    115,
    116,
    96,
    246,
    203,
    10063,
    204,
    205,
    20574,
    206,
    117,
    21203,
    10069,
    118,
    120,
    10074,
    10077,
    121,
    122,
    123,
    124,
    10083,
    125,
    127,
    179,
]  # все страны ЕС
INTERNATIONAL_MENA_GEO = [181, 10540, 210, 10020, 21586]  # Израиль, Саудовская Аравия, ОАЭ, Марокко, Оман
KUBR_GEO = [159, 187, 149, 225]  # Казахстан, Украина, Беларусь, Россия
INTERNATIONAL_USA_GEO = 84  # США
