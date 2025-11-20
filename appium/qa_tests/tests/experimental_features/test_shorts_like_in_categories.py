import json

import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.metrika.request_and_metrika import check_event_fields, get_log_by_regex

exp_params = {'flags': json.dumps({'categories_shorts_block': True})}


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('События video_preview_hover, show и click в блоке shorts')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'event_type, action',
    [
        ('video_preview_hover', 'wait'),
        ('show', 'wait'),
        ('click', 'click'),
    ],
)
def test_shorts_like_metrika(
    driver, config, lang, event_type, action
):  # TODO: удалить или оптимизировать при успешном покрытии этих кейсов разработкой https://st.yandex-team.ru/GAMES-38758
    """Объединенный тест для проверки метрик video_preview_hover, show и click в блоке shorts-like"""

    expected_pattern = rf'type={event_type}' r'(?=.*/block=shorts)(?=.*/wrapper=shorts)'
    if event_type == 'video_preview_hover':
        fields_to_check = ['autoplay', 'duration', 'item', 'page']
    else:
        fields_to_check = ['item', 'page', 'app_id']
    with allure.step('Открытие страницы категории "Аркады" с флагом categories_shorts_block'):
        driver.get(config.start_url(lang=lang, url=config.ARCADE_URL, params=exp_params, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
    if action == 'click':
        catalogue_page.click_on_game_card_in_shorts_like()
    with allure.step(f'Проверка лога с событием {expected_pattern}'):
        check_event_fields(driver, expected_pattern, fields_to_check)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Событие type=play_heartbeat в блоке shorts')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_shorts_like_heartbeat(driver, config, lang):
    event_name = 'play_heartbeat'
    expected_pattern = f'type={event_name}(?=.*/block=shorts)(?=.*/wrapper=shorts)'
    with allure.step('Открытие страницы категории "Аркады"'):
        driver.get(config.start_url(lang=lang, url=config.ARCADE_URL, params=exp_params, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
        catalogue_page.click_on_game_card_in_shorts_like()
        catalogue_page.switch_to_window(-1)
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern
    ), f'Должно отправляться событие {event_name} в блоке shorts'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Наличие блока shorts в категории Аркады')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_shorts_like_in_category(driver, config, lang):
    with allure.step('Открытие страницы категории "Аркады" с флагом categories_shorts_block'):
        driver.get(config.start_url(lang=lang, url=config.ARCADE_URL, params=exp_params))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка наличия блока shorts в каталоге'):
        shorts_block = catalogue_page.get_visible_element(CataloguePageLocators.FEED_BLOCK_SHORTS)
    with allure.step('Проверка, что в блоке shorts есть карточки игр'):
        game_cards = catalogue_page.get_game_cards(feed_block=shorts_block)
        assert len(game_cards) > 0, 'В блоке shorts нет карточек игр'
