import regex

import allure

from utilities.common.local_storage import LocalStorage
from data.langs_domains import LANG_RU
from locators.partners_events_locators import (
    PartnerFeedBlockLocators,
    PartnerEventsPageLocators,
    PartnerEventsCurrencyPageLocators,
)
from data.partner_events_data import EVENT_DESCRIPTION_DATA, ERIDS_DATA
from datetime import datetime


def normalize_dashes(s):
    """
    Небольшая утилита, чтобы привести все разной длины тире к одному виду
    """
    return regex.sub(r'\p{Pd}+', '-', s)


@allure.step('Проверяем корректность оффера')
def check_partner_offer_data(page, place):
    platform = 'mobile' if page.driver.is_mobile else 'desktop'
    expected_offer_disclaimer = EVENT_DESCRIPTION_DATA.format(ERIDS_DATA[platform][place])
    offer_disclaimer_locator = None

    match place:
        case 'feed':
            offer_disclaimer_locator = PartnerFeedBlockLocators.OFFER_DISCLAIMER
        case 'category':
            offer_disclaimer_locator = PartnerEventsPageLocators.OFFER_DISCLAIMER
        case 'payment':
            offer_disclaimer_locator = PartnerEventsCurrencyPageLocators.OFFER_DISCLAIMER
    with allure.step('Проверяем отображение данных баннера'):
        actual_offer_disclaimer = normalize_dashes(page.get_visible_element(locator=offer_disclaimer_locator).text)
        assert (
            actual_offer_disclaimer == expected_offer_disclaimer
        ), f'Тексты дисклеймеров отличаются: ожидаемый текст {expected_offer_disclaimer}, полученный текст {actual_offer_disclaimer}'


def disable_partner_tooltip(driver, lang):
    if lang == LANG_RU and not driver.is_mobile and not driver.is_int_service:
        current_time = datetime.now()
        timestamp_ms = int(current_time.timestamp() * 1000)

        ls = LocalStorage(driver)
        ls.set('yandexGames_balance_tooltip_showed', timestamp_ms)
        driver.refresh()
