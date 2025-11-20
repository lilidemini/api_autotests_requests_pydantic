from collections import namedtuple
from locators.partners_events_locators import PartnerEventsInfoPageLocators
from enum import StrEnum


legal_documents_sidebar = namedtuple('legal_documents_sidebar', ['url', 'locator', 'header'])


T_BANK_DOCUMENTS_DATA = {
    'Подробнее об условиях': legal_documents_sidebar(
        '/documents/rules-of-the-tbank-promotion.pdf', PartnerEventsInfoPageLocators.PROMO_RULES_LINK, ''
    ),
    'Программа лояльности Black': legal_documents_sidebar(
        'documents/loyalty-program-black-new-2.pdf', PartnerEventsInfoPageLocators.LOYALTY_PROGRAM, ''
    ),
    'Тарифы дебетовой карты Black': legal_documents_sidebar(
        'debit-cards/tinkoff-black/tariffs/', PartnerEventsInfoPageLocators.CARD_INFO, ''
    ),
}

EVENT_DESCRIPTION_DATA = (
    'Сроки акции: с 25.08.2025 г. по 25.11.2025 г. Black - черный. Подробнее на tbank.ru. АО "ТБанк" ИНН 7710140679, '
    'лицензия №2673. Реклама. Erid {}'
)

ERIDS_DATA = {
    'desktop': {
        'feed': 'CQH36pWzJqNS3L7Zn74AuoTkXgtx3imaZP9yszkVbzMzP1',
        'category': 'CQH36pWzJqNS3L7ZZexuZnPRx4i9hMR1ioRpP3eRQ8U3MA',
        'payment': 'CQH36pWzJqNS3L7ZbHHMJmRKmzV3PbBCTrqv4SC3w3a3EC',
    },
    'mobile': {
        'feed': 'CQH36pWzJqNS3L7ZkV2TuNHfdEYopTU45T2EmViyrggWD4',
        'category': 'CQH36pWzJqNS3L7ZUkrpd9P2T6JpofXtw4r3QcgLxCixkZ',
        'payment': 'CQH36pWzJqNS3L7ZT9xHUSTifUUCeH8pv9XJXZ12bnT5R9',
    },
}

class OuterLogging(StrEnum):
    CATALOGUE_PAYMENT = 'onShowMainPagePayment'
    PARTNER_PAGE = 'onShowEventPageBlock'
    FEED_BLOCK = 'onShowMainPageBlock'
    SIDEBAR_CATEGORY = 'onShowMenuEvent'
