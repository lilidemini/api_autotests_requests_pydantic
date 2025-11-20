import json
import allure
from selenium.webdriver.remote.webelement import WebElement
from urllib.parse import urlparse, parse_qs

from utilities.common.url_builder import URLBuilder
from utilities.game_search.search_game import get_games_ids_with_translated_screenshots, get_all_published_games
from data.games_screenshots_langs import GAMES_WITH_EN_SCREENSHOTS
from utilities.common.utils import get_platform_type_by_testname
from data.categories_tags import AMOUNT_OF_CARDS_IN_SUGGESTED_CATEGORY
from data.page_elements import STANDARD_NAVBAR_ITEMS
from pages.base_pages import BasePage
from pages.game_pages import GamePage
from datetime import datetime, timezone
from locators.adv_locators import CatalogueAdvLocators
from locators.catalogue_page_locators import CataloguePageLocators
from retry import retry
from selenium.common.exceptions import TimeoutException
from utilities.common.local_storage import LocalStorage


@allure.step('Получение ожидаемого URL для страницы {place}')
def get_expected_url_by_places(config, place: str, lang: str, params=None) -> str:
    match place:
        case 'main_feed':
            url = config.start_url(lang=lang, params=params)
        case 'category_feed':
            url = config.start_url(lang=lang, url=config.ARCADE_URL, params=params)
        case 'tag_feed':
            url = config.start_url(lang=lang, url=config.TAG_URL, params=params)
        case 'search_page':
            url = config.start_url(lang=lang, url=config.SEARCH_URL_MANY_GAMES, params=params)
        case 'developer_page':
            url = config.start_url(lang=lang, url=config.DEVELOPER_URL_MANY_GAMES, params=params)
        case 'error_page':
            url = config.start_url(lang=lang, url=config.URL_404, params=params)
        case 'profile_page':
            url = config.start_url(lang=lang, url=config.PROFILE_URL, params=params)
        case 'promo_page':
            url = config.start_url(lang=lang, url=config.PROMOS_URL, params=params)
        case 'game_page':
            url = config.start_url(lang=lang, url=config.GAME_URL_1212, params=params)
        case 'app_info_page':
            url = config.start_url(lang=lang, url=config.GAME_INFO_1212, params=params)
        case 'all_categories':
            url = config.start_url(lang=lang, url=config.HUB_CATEGORY_PAGE_URL, params=params)
        case 'all_tags':
            url = config.start_url(lang=lang, url=config.HUB_TAG_PAGE_URL, params=params)
        case _:
            raise Exception('URL not in list of pre-defined URLs!')
    return url


@allure.step('Открытие страницы каталога {place} по ссылке')
def open_catalogue_page_by_place(driver, config, place: str, lang: str, params):
    from pages.catalogue.catalogue_pages import CataloguePage

    catalogue_page_url = get_expected_url_by_places(config, place, lang, params)
    with allure.step(f'Переходим на страницу каталога {catalogue_page_url}'):
        driver.get(catalogue_page_url)
    return CataloguePage(driver)


@allure.step('Проверка открытия игры по элементу с ссылкой')
def check_game_link_can_open_by_web_element(driver, game_link_element: WebElement):
    raw_text_link = game_link_element.get_attribute('href')
    actual_text_link = raw_text_link.split('#')[0]  # get part of the url before first '#' sy

    page = BasePage(driver)
    current_open_pages = page.get_current_windows()
    page.scroll_to_web_element(game_link_element, align_to_top=False)
    game_link_element.click()
    assert page.new_window_opened(
        current_open_pages
    ), f'Не найдена новая открытая вкладка со ссылкой  "{actual_text_link}".'

    page.go_to_new_window(current_open_pages)
    GamePage(driver)
    assert actual_text_link in driver.current_url, (
        f'Ожидали, что будет открыта игра со ссылкой "{actual_text_link}" '
        f'(в SEO категории была найдена ссылка "{raw_text_link})", '
        f'но вместо этого видим открытую вкладку со ссылкой: "{driver.current_url}".'
    )
    driver.close()
    page.switch_to_window(0)


@allure.step('Установка значений local storage для отображения попап окна отключения рекламы')
def enable_no_ads_popup(driver):
    now = datetime(2000, 12, 31, 23, 59, 59).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    ls = LocalStorage(driver)

    shortcut_prompt_popup_data = {
        'popupShowCount': 1,
        'popupShowDate': now,
    }
    ls.set('yandexGames_catalog_shortcut_prompt_popup_data', json.dumps(shortcut_prompt_popup_data))

    no_ads_popup_data = {
        'firstVisitTime': str(datetime.timestamp(datetime.now()) - 12 * 60 * 60 * 1000),
    }
    ls.set('yandexGames_noAds_popup_data', json.dumps(no_ads_popup_data))

    driver.refresh()


def get_lang_for_domain(domain, is_int_service=False) -> tuple[str, str]:
    """
    Метод возвращает язык и TLD для сервиса в зависимости от типа сервиса
    """
    domain_mapping = {
        'ru': ('ru', None),
        'com': ('com', None),
        'com.tr': ('com', 'tr') if is_int_service else ('com.tr', None),
        'kz': ('com', 'kk') if is_int_service else ('kz', None),
    }
    return domain_mapping.get(domain, (None, None))


@allure.step('Формирование необходимых элементов шапки страницы')
def form_header_items_list(driver):
    """
    Метод создан для формирования необходимых компонентов шапки, в зависимости от сервиса, языка и платформы
    """
    is_mobile = driver.is_mobile
    result = STANDARD_NAVBAR_ITEMS.copy()
    if not is_mobile:
        result.remove('burger__wrapper')
    return result


@retry(TimeoutException, tries=5, delay=0.5)
def get_game_with_promo_badge_with_retries(driver, config, lang):
    driver.get(config.start_url(lang=lang))
    page = BasePage(driver)
    with allure.step('Поиск промо-игры после рефреша каталога'):
        page.scroll_down()
        return page.element_clickable(CataloguePageLocators.GAME_CARD_WITH_PROMO_BADGE, timeout=3)


@allure.step('Получаем локатор для рекламного блока в каталоге, в зависимости от сервиса и платформа')
def get_catalogue_adv_locator(driver, fakegeo=None):
    if fakegeo:  # ждем новую архитектуру на межнаре
        return CatalogueAdvLocators.FEED_MONETIZATION_ITEM
    elif driver.is_mobile and driver.is_int_service:
        return CatalogueAdvLocators.FEED_BLOCK_MONETIZATION
    else:
        return CatalogueAdvLocators.FEED_MONETIZATION_BLOCK_YANDEX_NEW


def get_elements_count_in_viewport(driver, css_selector):
    """Метод для подсчета видимых элементов на экране (только во viewport)"""
    visible_element_count = driver.execute_script(
        '''
                return [...document.querySelectorAll('SELECTOR')]
                    .filter(el => {
                        const rect = el.getBoundingClientRect();
                        const style = getComputedStyle(el);
                        return (
                            rect.top >= 0 &&
                            rect.top <= window.innerHeight &&
                            style.display !== 'none' &&
                            style.visibility !== 'hidden' &&
                            rect.width > 0 &&
                            rect.height > 0
                        );
                    }).length;
            '''.replace(
            'SELECTOR', css_selector
        )
    )
    return visible_element_count


@allure.step('Поиск первой игры из списка в аппсете')
def find_first_game_in_set(games_ids: list[int], appset: set[int]) -> int:
    return next((game_id for game_id in games_ids if game_id in appset), None)


@allure.step('Получение игры с переведенными на EN скриншотами')
def get_game_with_localized_screenshots(games_ids: list[int]) -> int:
    game_id = find_first_game_in_set(games_ids, GAMES_WITH_EN_SCREENSHOTS)
    if not game_id:
        with allure.step('Сбор переведенных игр среди всех опубликованных игр'):
            games_list = get_all_published_games()
            appset = get_games_ids_with_translated_screenshots(games_list)
            game_id = find_first_game_in_set(games_ids, appset)
    assert game_id, 'Не смогли найти переведенную игру из исходного списка игр'
    return game_id


@allure.step('Получение ожидаемого количества игр')
def get_expected_amount_of_game_card_in_suggested_block(driver):
    platform_type = get_platform_type_by_testname(driver)
    return AMOUNT_OF_CARDS_IN_SUGGESTED_CATEGORY[platform_type]


@allure.step('Получение значения параметра "v" из ссылки og:image')
def get_param_from_url(og_image_url) -> int:
    parsed_url = urlparse(og_image_url)
    query_params = parse_qs(parsed_url.query)
    v_value = query_params.get('v', [None])[0]
    if v_value is None:
        raise ValueError(f'Параметр "v" отсутствует в URL og:image: {og_image_url}')
    return int(v_value)


@allure.step('Проверка соответствия значения параметра текущей дате')
def check_timestamp_param_in_url(v_timestamp):
    """
    Проверяет, что параметр timestamp в URL соответствует началу текущего дня по UTC
    :param v_timestamp: значение параметра "v" в URL
    """
    with allure.step('Вычисление начала текущего дня по UTC'):
        now = datetime.now(timezone.utc)
        current_day = datetime(now.year, now.month, now.day, 0, 0, 0, tzinfo=timezone.utc)
        current_day_timestamp = int(current_day.timestamp()) * 1000
    with allure.step('Проверка, что timestamp соответствует началу текущего дня'):
        assert v_timestamp == current_day_timestamp, (
            f'Параметр "v" ({v_timestamp}) не соответствует началу текущего дня UTC '
            f'(ожидалось: {current_day_timestamp})'
        )


@allure.step('Открытие игры "{game_title}" из поисковой выдачи по точному названию')
def open_game_from_search_result(driver, config, game_title: str, params: dict | None = None):
    from pages.catalogue.catalogue_pages import CataloguePage

    params = {'query': game_title} | params
    url = URLBuilder(config).add_path_segment('search').add_query_params(params=params).build()

    with allure.step(f'Поиск игры "{game_title}" в выдаче'):
        driver.get(url)
        catalogue_page = CataloguePage(driver)
        cards = catalogue_page.get_search_feed_cards(fast=True)

        is_game_found = False
        for game_card in cards:
            game_card_title = (
                catalogue_page.get_present_element(CataloguePageLocators.GAME_CARD_TITLE, parent_element=game_card)
                .get_attribute('textContent')
                .strip()
            )
            if game_card_title == game_title:
                is_game_found = True
                break
        assert is_game_found, f'Игра "{game_title}" не найдена в поисковой выдаче'

    with allure.step(f'Открытие игры "{game_title}"'):
        game_card.click()
        catalogue_page.number_of_windows_to_be(2)
        catalogue_page.switch_to_window(-1)

    return GamePage(driver)
