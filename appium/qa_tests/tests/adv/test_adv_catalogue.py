import allure
import pytest

from utilities.common.adv_helpers import assert_adv_is_opened
from utilities.catalogue.utils import get_catalogue_adv_locator, get_elements_count_in_viewport
from utilities.common.utils import get_expected_lang, get_rsya_adv_mocks_dict
from data.langs_domains import DEFAULT_LANGS
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import ServiceNames, MAIN_SERVICES, DEFAULT_SERVICE_LIST
from locators.adv_locators import GridAdvLocators
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.adv.adv_catalogue_mapping import (
    test_adv_is_presented_in_catalogue_pages_mapping,
    test_clicking_on_yandex_ads_in_catalogue_mapping,
    test_yandex_ads_update_banners_in_catalogue_mapping,
    test_displaying_yandex_adv_in_by_and_kz_mapping,
    test_grid_adv_in_catalogue_pages_mapping,
    test_no_grid_adv_on_dev_and_hub_page_mapping,
    test_check_gpt_script_is_not_loaded_mapping,
    test_grid_adv_on_tag_page_with_small_feed_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.catalogue.utils import open_catalogue_page_by_place
from utilities.metrika.request_and_metrika import (
    get_ad_seq_id_adv,
    get_request_sent_with_retries,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize(
    'lang, place, params',
    [
        ('ru', 'tag_feed', {}),
        ('ru', 'search_page', {}),
        ('ru', 'developer_page', {}),
        ('en', 'main_feed', {'fakegeo': USA_WASHINGTON_FAKEGEO}),
        ('en', 'category_feed', {'fakegeo': USA_WASHINGTON_FAKEGEO}),
        ('en', 'tag_feed', {'fakegeo': USA_WASHINGTON_FAKEGEO}),
        ('en', 'search_page', {'fakegeo': USA_WASHINGTON_FAKEGEO}),
        ('en', 'developer_page', {'fakegeo': USA_WASHINGTON_FAKEGEO}),
    ],
    ids=[
        'ru_tld-rsya_adv-tag_feed',
        'ru_tld-rsya_adv-search_feed',
        'ru_tld-rsya_adv-developer_feed',
        'com_tld-rsya_waterfall-main_feed-fakegeo',
        'com_tld-rsya_waterfall-category_feed-fakegeo',
        'com_tld-rsya_waterfall-tag_feed-fakegeo',
        'com_tld-rsya_waterfall-search_feed-fakegeo',
        'com_tld-rsya_waterfall-developer_feed-fakegeo',
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_adv_is_presented_in_catalogue_pages_mapping)
@allure.severity(severity_level='CRITICAL')
def test_adv_is_presented_in_catalogue_pages(driver, config, place, lang, params, final_search_for_adv_error, platform):
    params = params.update(get_rsya_adv_mocks_dict())
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang, params=params)
    catalogue_page.check_yandex_adv_with_retries(fakegeo=params)
    catalogue_page.check_adv_block_placement_in_feed(place)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_clicking_on_yandex_ads_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('place', ['main_feed', 'category_feed', 'search_page', 'developer_page'])
# этот тест специально оставлен для проверки рекламы на реальных блоках
def test_clicking_on_yandex_ads_in_catalogue(driver, config, final_search_for_adv_error, platform, place):
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=get_expected_lang(driver), params=None)
    catalogue_page.check_yandex_adv_with_retries()
    catalogue_page.check_adv_block_placement_in_feed(place)
    with allure.step('Проверяем, что по клику на рекламу открылся внешний сайт в новой вкладке'):
        catalogue_page.click_catalogue_ads()
        assert_adv_is_opened(driver, config, catalogue_page)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_yandex_ads_update_banners_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_yandex_ads_update_banners_in_catalogue(driver, config, final_search_for_adv_error):
    log_pattern = 'type=adv_show/tag=catalog'
    lang = driver.service_config.default_int_lang

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang, params=get_rsya_adv_mocks_dict()))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка рекламного блока на главной странице'):
        catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=get_catalogue_adv_locator(driver))
        first_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=log_pattern)
    with allure.step('Проверка рекламного блока на странице категории'):
        catalogue_page.open_random_category()
        catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=get_catalogue_adv_locator(driver))
        second_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=log_pattern)
    assert (
        second_ad_seq_id_value != first_ad_seq_id_value
    ), f'Ожидали, что значение {second_ad_seq_id_value} будет отличное от {first_ad_seq_id_value}. Но они одинаковые'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only Yandex scenario
@pytest.mark.not_for_headless
@allure.description(test_displaying_yandex_adv_in_by_and_kz_mapping)
@pytest.mark.parametrize('domain', ['by', 'kz'])
@allure.severity(severity_level='CRITICAL')
def test_displaying_yandex_adv_in_by_and_kz(driver, config, final_search_for_adv_error, domain):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    place = 'main_feed'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.MAIN_URL, custom_tld=domain))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_yandex_adv_with_retries()
    catalogue_page.check_adv_block_placement_in_feed(place)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('place', ['tag_feed', 'category_feed', 'search_page'])
@allure.description(test_grid_adv_in_catalogue_pages_mapping)
@allure.severity(severity_level='CRITICAL')
def test_grid_adv_in_catalogue_pages(driver, config, place, lang, final_search_for_adv_error):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    min_adv_count = 3  # в гридовой рекламе могут быть неподборы, но ожидаем хотя бы 3 на экране
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang, params=None)
    grid_adv_blocks = catalogue_page.wait_for_grid_adv()
    visible_game_cards_count = get_elements_count_in_viewport(
        driver, css_selector=CataloguePageLocators.GAME_CARD_IMAGE[1]
    )
    with allure.step('Проверяем количество плиток гридовой рекламы относительно количества видимых карточек игры'):
        expected_grid_adv_count = visible_game_cards_count // 2  # помещается 2 ряда карточек на экране
        actual_grid_adv_count = len(grid_adv_blocks)
        assert min_adv_count <= actual_grid_adv_count <= expected_grid_adv_count, (
            f'Ожидали увидеть количество гридовой рекламы <= {expected_grid_adv_count}, но хотя бы {min_adv_count} '
            f'(количество видимых карточек игры {visible_game_cards_count} / 2), а получили {actual_grid_adv_count}'
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('place', ['developer_page', 'all_tags'])
@allure.description(test_no_grid_adv_on_dev_and_hub_page_mapping)
@allure.severity(severity_level='CRITICAL')
def test_no_grid_adv_on_dev_and_hub_page(driver, config, place, final_search_for_adv_error):
    lang = get_expected_lang(driver)
    catalogue_page = open_catalogue_page_by_place(
        driver, config, place=place, lang=lang, params=get_rsya_adv_mocks_dict()
    )
    with allure.step('Проверяем, что гридовая РСЯ реклама не отображается'):
        catalogue_page.wait_element_not_to_appear(GridAdvLocators.GRID_TILE_SKELETON)
        catalogue_page.wait_element_not_to_appear(GridAdvLocators.GRID_ADV_ELEMENT, check_time=1)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_grid_adv_on_tag_page_with_small_feed_mapping)
@allure.severity(severity_level='CRITICAL')
def test_grid_adv_on_tag_page_with_small_feed(driver, config, final_search_for_adv_error):
    with allure.step('Открываем страницу тега'):
        driver.get(config.start_url(url=config.TAG_SMALL_FEED_URL, params=get_rsya_adv_mocks_dict()))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что гридовая РСЯ реклама не отображается'):
        catalogue_page.wait_element_not_to_appear(GridAdvLocators.GRID_TILE_SKELETON)
        catalogue_page.wait_element_not_to_appear(GridAdvLocators.GRID_ADV_ELEMENT, check_time=1)
    with allure.step('Сужаем окно браузера и обновляем страницу'):
        driver.set_window_size(800, 600)
        driver.refresh()
    with allure.step('Проверяем что гридовая реклама отображается'):
        assert catalogue_page.is_element_present(
            GridAdvLocators.GRID_TILE_SKELETON
        ), f'Не появился скелетон гридовой рекламы с локатором {GridAdvLocators.GRID_TILE_SKELETON}'
        assert catalogue_page.is_element_visible(
            GridAdvLocators.GRID_ADV_ELEMENT
        ), f'Не отображается гридовая реклама с локатором {GridAdvLocators.GRID_ADV_ELEMENT}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_check_gpt_script_is_not_loaded_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_gpt_script_is_not_loaded(driver, config, final_search_for_adv_error):
    expected_pattern = 'gpt.js'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.MAIN_URL_COM))
    response = get_request_sent_with_retries(driver, expected_request_url=expected_pattern)
    with allure.step('Проверка, что запрос НЕ найден'):
        assert not response, f'Запрос, содержащий "{expected_pattern}", был найден в логах.'
