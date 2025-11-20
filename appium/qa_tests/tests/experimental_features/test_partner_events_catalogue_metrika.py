import allure
import pytest

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.partner_events_data import OuterLogging
from locators.left_menu_page_locators import LeftMenuPageLocators
from pages.currency.balance_modal_element_page import BalanceModalElement
from locators.game_page_locators import GamePageLocators
from locators.partners_events_locators import (
    PartnerFeedBlockLocators,
    PartnerEventsPageLocators,
    PartnerEventsInfoPageLocators,
    PartnerTooltipLocators,
)
from data.langs_domains import LANG_RU
from data.services_config_data import ServiceNames
from pages.catalogue.catalogue_pages import CataloguePage
from locators.main_page_locators import MainPageLocators
from utilities.common.url_builder import ServiceURLBuilder
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    check_event_fields,
    get_log_by_regex,
    get_metrika_logs,
)
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from mapping.metrika.partner_events_catalogue_metrika_mapping import (
    test_metrika_partner_banner_balance_popup_in_catalogue_mapping,
    test_metrika_partner_banner_disable_ads_in_catalogue_mapping,
    test_metrika_partner_banner_catalogue_feed_mapping,
    test_metrika_click_partner_banner_catalogue_feed_mapping,
    test_metrika_click_more_games_partner_banner_catalogue_feed_mapping,
    test_partner_tooltip_catalogue_metrika_mapping,
    test_partner_tooltip_catalogue_click_metrika_mapping,
    test_metrika_sidebar_show_events_mapping,
    test_outer_metrika_partner_page_mapping,
    test_outer_metrika_feed_block_mapping,
)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_partner_banner_balance_popup_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_balance_popup_in_catalogue(driver, config, platform):
    lang, metrika_event = LANG_RU, OuterLogging.CATALOGUE_PAYMENT
    prepare_user_for_currency(driver, config, lang=lang, is_login=False)
    CataloguePage(driver)
    disable_partner_tooltip(driver, lang=LANG_RU)
    balance_popup = CataloguePage(driver).open_balance_popup()
    balance_popup.click_top_up_balance_button()
    with allure.step(f'Проверка события {metrika_event} в консоли'):
        wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_partner_banner_disable_ads_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_disable_ads_in_catalogue(driver, config, platform):
    lang, metrika_event = LANG_RU, OuterLogging.CATALOGUE_PAYMENT
    prepare_user_for_currency(driver, config, lang, is_login=False)
    passport_popup = CataloguePage(driver).open_passport_popup(MainPageLocators.USER_PASSPORT_CONTROL_NO_LOGIN)
    passport_popup.click_disable_adv_button()
    with allure.step(f'Проверка события {metrika_event} в консоли'):
        wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'item, type',
    [
        ('game', 'show'),
        ('block', 'show'),
        ('game', 'video_preview_hover'),
    ],
)
@allure.description(test_metrika_partner_banner_catalogue_feed_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_catalogue_feed(
    driver, config, platform, item, opened_partner_events_block_in_feed, type
):

    if platform == 'mobile' and item == 'game':  # TODO: убрать после GAMES-38582
        expected_pattern = rf'type=show(?=.*\bitem={item}\b)(?=.*\bblock=partner_event\b)'
    else:
        expected_pattern = (
            rf'type={type}(?=.*\bitem={item}\b)(?=.*\bpartner_event_type=tbank\b)(?=.*\bblock=partner_event\b)'
        )

    fields_to_check = [
        'block_index',
        'card',
        'page',
        'wrapper',
        'request_id',
    ]
    check_event_fields(driver, expected_pattern, fields_to_check)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'click_target, expected_elem, allure_step_text, target_locator',
    [
        (
            PartnerFeedBlockLocators.BLOCK_CAROUSEL_GAME,
            'card',
            'Переход в игру по клику в карточку игры из блока "Т-банк"',
            GamePageLocators.HEADER_SERVICE_LOGO,
        ),
        (
            PartnerFeedBlockLocators.BLOCK_HEADER,
            'header_title',
            'Переход по заголовку из партнерского блока "Т-банк"',
            PartnerEventsPageLocators.GENERAL_BLOCK,
        ),
        (
            PartnerFeedBlockLocators.BLOCK_HEADER_LOGO,
            'header_icon',
            'Переход по логотипу партнера из партнерского блока "Т-банк"',
            PartnerEventsPageLocators.GENERAL_BLOCK,
        ),
        (
            PartnerFeedBlockLocators.BLOCK_DESCRIPTION_LINK,
            'legal_conditions',
            'Переход по ссылке "Почитать условия" из партнерского блока "Т-банк"',
            PartnerEventsInfoPageLocators.MODULE_POPUP,
        ),
    ],
    ids=[
        'card',
        'header_title',
        'header_icon',
        'legal_conditions',
    ],
)
@allure.description(test_metrika_click_partner_banner_catalogue_feed_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_click_partner_banner_catalogue_feed(
    driver,
    config,
    platform,
    opened_partner_events_block_in_feed,
    click_target,
    expected_elem,
    allure_step_text,
    target_locator,
):
    if platform == 'mobile' and expected_elem == 'card':  # TODO: убрать после GAMES-38582
        expected_pattern = rf'type=click(?=.*\belem={expected_elem}\b)(?=.*\bblock=partner_event\b)'
    else:
        expected_pattern = (
            rf'type=click(?=.*\belem={expected_elem}\b)(?=.*\bpartner_event_type=tbank\b)(?=.*\bblock=partner_event\b)'
        )
    fields_to_check = ['page', 'url', 'item']

    with allure.step(allure_step_text):
        opened_partner_events_block_in_feed.find_element_and_click(click_target)
        if expected_elem == 'card':
            opened_partner_events_block_in_feed.switch_to_window(-1)
        opened_partner_events_block_in_feed.get_visible_element(target_locator)
    check_event_fields(driver, expected_pattern, fields_to_check)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.not_for_headless
@allure.description(test_metrika_click_more_games_partner_banner_catalogue_feed_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_click_more_games_partner_banner_catalogue_feed(
    driver,
    config,
    opened_partner_events_block_in_feed,
):
    base_pattern = r'(?=.*\belem=more_games\b)(?=.*\bpartner_event_type=tbank\b)(?=.*\bblock=partner_event\b)'
    expected_click_pattern = rf'type=click{base_pattern}'
    expected_show_pattern = rf'type=show{base_pattern}'
    fields_to_check = ['page', 'url', 'item']

    with allure.step('Скролл карусели партнерского блока "Т-банк"'):
        arrow_locator = PartnerFeedBlockLocators.BLOCK_CAROUSEL_ARROW
        opened_partner_events_block_in_feed.click_arrow_carousel(arrow_locator, 'Right')
    with allure.step('Проверка отправки события type=show c elem=more_games'):
        check_event_fields(driver, expected_show_pattern, fields_to_check)
    with allure.step('Переход по кнопке "Все игры" из карусели'):
        opened_partner_events_block_in_feed.find_element_and_click(PartnerFeedBlockLocators.BLOCK_CAROUSEL_MORE_GAMES)
        opened_partner_events_block_in_feed.get_visible_element(PartnerEventsPageLocators.GENERAL_BLOCK)
    with allure.step('Проверка отправки события type=click c elem=more_games'):
        check_event_fields(driver, expected_click_pattern, fields_to_check)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description(test_partner_tooltip_catalogue_metrika_mapping)
def test_partner_tooltip_catalogue_metrika(driver, config):
    with allure.step('Переход на страницу каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()  # тултип будет отображаться после загрузки баланса
    with allure.step('Проверка наличия тултипа и закрытие его кликом на крестик'):
        catalogue_page.get_visible_element(PartnerTooltipLocators.PARTNER_TOOLTIP)
        catalogue_page.click_through(catalogue_page.get_present_element(PartnerTooltipLocators.CLOSE_BUTTON))
        catalogue_page.wait_element_disappear(PartnerTooltipLocators.PARTNER_TOOLTIP)
    with allure.step('Проверка метрик show & hide'):
        logs = get_metrika_logs(driver)
        assert get_log_by_regex(
            driver, post_data_pattern='type=show/.*block=balance_tooltip', logs=logs
        ), 'Не получили метрику show для тултипа'
        assert get_log_by_regex(
            driver, post_data_pattern='type=hide/.*block=balance_tooltip', logs=logs
        ), 'Не получили метрику hide для тултипа'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description(test_partner_tooltip_catalogue_click_metrika_mapping)
def test_partner_tooltip_catalogue_click_metrika(driver, config):
    with allure.step('Переход на страницу каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()  # тултип будет отображаться после загрузки баланса
    with allure.step('Проверка метрики click'):
        tooltip_element = catalogue_page.get_visible_element(PartnerTooltipLocators.PARTNER_TOOLTIP)
        catalogue_page.click_through(tooltip_element)
        BalanceModalElement(driver)
        assert get_log_by_regex(
            driver, post_data_pattern='type=click/.*block=balance_tooltip'
        ), 'Не получили метрику click для тултипа'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_sidebar_show_events_mapping)
def test_metrika_sidebar_show_events(driver, config, platform):
    pattern = r'/type=show/page=main/block=left_panel_category/item=cat_partner_event/.*?/partner_event_type=tbank/'

    with allure.step('Открытие главной страницы'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    if driver.is_mobile:
        catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
    with allure.step('Проверка метрик type=show и pixel'):
        logs = get_metrika_logs(driver)
        log = get_log_by_regex(driver, post_data_pattern=pattern, logs=logs)
        assert log, f'Не получили метрику с паттерном {pattern}'
        wait_metrika_request_sent(driver, in_post_data=OuterLogging.SIDEBAR_CATEGORY, logs=logs)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_outer_metrika_partner_page_mapping)
def test_outer_metrika_partner_page(driver, config, platform):
    partner_url = ServiceURLBuilder(config).add_path_segment('partner-events/tbank').build()
    metrika_event = OuterLogging.PARTNER_PAGE

    with allure.step('Открытие страницы партнера'):
        driver.get(config.start_url(url=partner_url))
        CataloguePage(driver)
    with allure.step(f'Проверка метрики {metrika_event}'):
        wait_metrika_request_sent(driver, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_outer_metrika_feed_block_mapping)
def test_outer_metrika_feed_block(driver, config, platform, opened_partner_events_block_in_feed):
    metrika_event = OuterLogging.FEED_BLOCK
    with allure.step(f'Проверка метрики {metrika_event}'):
        wait_metrika_request_sent(driver, in_post_data=metrika_event)
