import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from data.page_elements import FEED_UPDATE_BUTTON, NEW_BADGE_TEXT, TOP_BADGE_TEXT
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.network.utils import set_network_connection
from data.langs_domains import (
    GENERAL_UNSUPPORTED_LANG,
    GAMES_UNSUPPORTED_LANG,
    DEFAULT_LANGS,
    DEFAULT_LANGS_WITH_RTL,
    INT_LANGS,
)
from data.services_config_data import (
    DEFAULT_SERVICE_LIST,
    ServiceNames,
    DISTRIB_SERVICES,
    NON_ENG_INT_SERVICES,
)
from locators.catalogue_page_locators import (
    CataloguePageLocators,
    PlayhopCataloguePageLocators,
)
from locators.main_page_locators import MainPageLocators
from mapping.catalogue.catalogue_mapping import (
    test_main_catalogue_page_feed_mapping,
    test_game_show_v1_request_in_catalog_mapping,
    test_displaying_age_badge_profile_mapping,
    test_displaying_age_badge_catalogue_mapping,
    test_games_unsupported_langs_catalogue_query_param_mapping,
    test_sse_request_mapping,
    test_check_elements_on_promo_page_mapping,
    test_check_elements_promo_cards_mapping,
    test_check_texts_on_promo_cards_mapping,
    test_pin_games_in_category_blocks_mapping,
    test_tag_page_mapping,
    test_catalogue_game_rating_mapping,
    test_no_game_rating_in_category_new_mapping,
    test_catalogue_page_click_mapping,
    test_unsupported_langs_catalogue_query_param_mapping,
    test_feed_update_button_mapping,
    test_displaying_badges_new_and_top_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.profile_pages import ProfilePage
from pages.promo_pages import PromosPage
from utilities.api_helpers.base_client import APIHelper
from utilities.catalogue.utils import get_expected_url_by_places
from utilities.common.skip_testing_entity import skip_some_pages_for_distrib_services
from utilities.game.rating_helpers import check_rating_color_values, get_expected_game_rating_color_per_service
from utilities.metrika.request_and_metrika import get_request_sent_with_retries, get_specific_request
from utilities.common.utils import (
    get_elem_for_pages,
    error_with_attach,
    insert_data_into_locator,
    get_expected_lang,
)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_main_catalogue_page_feed_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, screen_count',
    [('desktop', 3), ('mobile_tablet', 4), ('mobile', 5)],
    ids=['desktop', 'mobile_tablet', 'mobile'],
)
def test_main_catalogue_page_feed(driver, config, lang, platform, screen_count):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Скролл ленты игр на {screen_count} экранов'):
        numbered_locator = (
            CataloguePageLocators.FEED_GROUP_NUMBERED_TOUCH
            if driver.is_mobile
            else CataloguePageLocators.FEED_GROUP_NUMBERED
        )
        counted_block_locator = insert_data_into_locator(numbered_locator, screen_count + 1)
        catalogue_page.scroll_feed_for_specific_block(locator=counted_block_locator)
    soft = SoftAsserts()
    catalogue_page.soft_check_expected_block_types_in_feed(soft)
    catalogue_page.soft_check_catalogue_feed_sections(soft, config, lang)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('name', ['arcade', 'editors_choice', 'header_logo', 'all_games'])
@allure.description(test_catalogue_page_click_mapping)
@allure.severity(severity_level='NORMAL')
def test_catalogue_page_click(driver, config, name):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы каталога'):
        skip_some_pages_for_distrib_services(driver, name)
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка переходов на странице каталога'):
        element = get_elem_for_pages(name)
        assert element, f'Недоступен элемент {name}'
        clickable_element = catalogue_page.element_clickable(element)
        catalogue_page.click_through(clickable_element)
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(2)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)
        catalogue_page.check_sidebar_element_active(element)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_tag_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'lang, expected_common_title, games_case_sensitive',
    [('ru', 'Игры', False), ('en', 'Games', True), ('de', 'Spiele', True), ('es', 'Juegos', True)],
    ids=['ru', 'en', 'de', 'es'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_tag_page(driver, lang, config, expected_common_title, games_case_sensitive, platform):
    expected_tag = '3d'
    with allure.step(f'Открытие страницы тега {expected_tag}'):
        driver.get(config.start_url(lang, url=config.TAG_URL))
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(2, timeout=3)
    soft = SoftAsserts()
    catalogue_page.soft_check_expected_block_types_in_feed(soft)
    catalogue_page.soft_check_tag_feed_section(soft, name=expected_tag)
    soft.assert_all()
    with allure.step(f'Проверка, что заголовок ленты содержит "{expected_tag}" и "{expected_common_title}"'):
        catalogue_page.check_category_name(expected_tag, case_sensitive=False)
        catalogue_page.check_category_name(expected_common_title, case_sensitive=games_case_sensitive)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Переходы по страницам каталога со страницы профиля')
@allure.severity(severity_level='NORMAL')
def test_profile_page_click_(driver, config, lang):
    name = 'header_logo'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка переходов по страницам каталога со страницы профиля '):
        element = get_elem_for_pages(name)
        profile_page.get_visible_element(element).click()
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(2)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_game_show_v1_request_in_catalog_mapping)
@allure.severity(severity_level='CRITICAL')
def test_game_show_v1_request_in_catalog(driver, config, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    expected_request = r'game-show/v1'
    expected_status_code = 204
    response = get_request_sent_with_retries(driver, expected_request_url=expected_request)
    with allure.step(f'Проверка, что запрос найден и содержит код ответа {expected_status_code}'):
        assert response, f'Запрос, содержащий "{expected_request}", не был найден в логах после 3 попыток.'
        actual_status_code = response.get('status', None)
        assert actual_status_code == expected_status_code, error_with_attach(
            f'Ожидаемый статус код запроса {expected_request} был {expected_status_code}, фактический: {actual_status_code}',
            response,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка показа элементов на разных страницах каталога')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('place', ['main_feed', 'category_feed', 'tag_feed', 'search_page'])
def test_check_elements_on_different_catalogue_pages(driver, config, platform, place):
    lang = get_expected_lang(driver)
    with allure.step(f'Открытие страницы "{place}"'):
        url = get_expected_url_by_places(config, place, lang=lang)
        driver.get(url)
    with allure.step('Инициализируем страницу каталога и проверяем элементы'):
        catalogue_page = CataloguePage(driver)
        soft = SoftAsserts()
        catalogue_page.soft_check_header_elements(soft_assert=soft)
        catalogue_page.soft_check_sidebar(soft_assert=soft)
        catalogue_page.soft_check_feed(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_elements_on_promo_page_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_check_elements_on_promo_page(driver, config, platform):
    with allure.step('Открытие страницы промо'):
        driver.get(config.start_url(url=config.PROMOS_URL))
    with allure.step('Инициализируем страницу Промо и проверяем элементы'):
        promos_page = PromosPage(driver)
        soft = SoftAsserts()
        promos_page.soft_check_elements_on_promo_page(soft_assert=soft)
        promos_page.soft_check_header_elements(soft_assert=soft)
        promos_page.soft_check_sidebar(soft_assert=soft)
        promos_page.soft_check_footer(soft_assert=soft)
        soft.assert_true(promos_page.is_element_present(PlayhopCataloguePageLocators.PROMO_BLOCK))
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_elements_promo_cards_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_check_elements_promo_cards(driver, platform, config):
    with allure.step('Открытие страницы промо'):
        driver.get(config.start_url(url=config.PROMOS_URL))
        promos_page = PromosPage(driver)
    promo_cards = promos_page.get_promo_cards_elements()
    soft = SoftAsserts()
    for promo_card in promo_cards:
        driver.execute_script('arguments[0].scrollIntoView();', promo_card)
        promos_page.soft_check_elements_on_promo_card(soft_assert=soft, promo_card_element=promo_card)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_texts_on_promo_cards_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_check_texts_on_promo_cards(driver, platform, config):
    with allure.step('Открытие страницы промо'):
        driver.get(config.start_url(url=config.PROMOS_URL))
        promos_page = PromosPage(driver)
        promo_cards = promos_page.get_promo_cards_elements()
        soft = SoftAsserts()
    for promo_card in promo_cards:
        driver.execute_script('arguments[0].scrollIntoView();', promo_card)
        promos_page.soft_check_texts_on_promo_cards(soft_assert=soft, promo_card_element=promo_card)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_unsupported_langs_catalogue_query_param_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', GENERAL_UNSUPPORTED_LANG)
def test_unsupported_langs_catalogue_query_param(driver, config, lang):
    unsupported_langs = {f'{lang}': {'params': {'lang': f'{lang}'}, 'straight': True}}
    with allure.step(f'Открытие страницы каталога на языке {lang}'):
        driver.get(config.start_url(lang=f'{lang}', url=config.MAIN_URL, **unsupported_langs[f'{lang}']))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка, что каталог открылся на соответствующем языке'):
        expected_int_lang = driver.service_config.default_int_lang
        expected_lang_locator = insert_data_into_locator(MainPageLocators.HTML_LANG_PER_LANG, expected_int_lang)
        catalogue_page.get_visible_element(expected_lang_locator)
    current_url = catalogue_page.driver.current_url
    expected_url = config.MAIN_URL_COM
    if driver.games_service not in NON_ENG_INT_SERVICES:
        # В задаче GAMES-31107 решили не делать редирект на WowSpiele и JuegoCasa
        catalogue_page.check_url_without_lang_param(expected_url)
    else:
        with allure.step('Проверка, что в URL отображается параметр "lang="'):
            assert 'lang=' in current_url, f'В URL не отображается параметр "lang=": {current_url}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip only for Games
@allure.description(test_games_unsupported_langs_catalogue_query_param_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', GAMES_UNSUPPORTED_LANG)
def test_games_unsupported_langs_catalogue_query_param(driver, config, lang):
    unsupported_langs = {f'{lang}': {'params': {'lang': f'{lang}'}, 'straight': True}}
    with allure.step(f'Открытие страницы каталога на языке {lang}'):
        driver.get(config.start_url(lang=f'{lang}', url=config.MAIN_URL, **unsupported_langs[f'{lang}']))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка, что каталог открылся на английском языке'):
        catalogue_page.get_visible_element(MainPageLocators.HTML_LANG_EN)
    expected_url = config.MAIN_URL_COM
    catalogue_page.check_url_without_lang_param(expected_url)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_displaying_age_badge_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', [*INT_LANGS, 'ar'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_displaying_age_badge_catalogue(driver, config, lang, platform):
    with allure.step('Открытие страницы категории "Казино"'):
        driver.get(config.start_url(lang=lang, url=config.CASINO_URL))
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_to_bottom()
    with allure.step('Проверка все бейджи 18+ на карточке игры'):
        badges = driver.find_elements(*CataloguePageLocators.GAME_CARD_AGE_BADGE)
        badge_ages = [badge.text for badge in badges]
        assert all(age == '18+' for age in badge_ages), 'На странице присутствуют игры не 18+'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_displaying_age_badge_profile_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_displaying_age_badge_profile(driver, config, platform):
    driver.get(config.start_url(lang='ru'))  # TODO: убрать после задачи GAMES-30035
    with allure.step('Открытие игры "Казино"'):
        driver.get(config.start_url(lang='ru', url=config.PLAY_URL_CASINO, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        GamePage(driver)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang='ru', url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка бейджа 18+ на карточке игры'):
        badge = profile_page.get_visible_element(CataloguePageLocators.GAME_CARD_AGE_BADGE)
        assert badge.text == '18+', f'Возрастной рейтинг бейджа {badge.text}, а не 18+'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_sse_request_mapping)
def test_sse_request(driver, config):
    expected_request = '/v1/sse/'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    with allure.step(f'Поиск "{expected_request}" запроса среди отправленных в браузере'):
        found_sse_request = get_specific_request(driver, in_url=expected_request).get('url')
        api = APIHelper(config)
    sse_result = api.get_sse_stream_result_by_url(driver, url=found_sse_request)
    with allure.step(f'Проверка полей в запросе {expected_request}'):
        sse_data = sse_result.get('data', None)
        assert sse_data, error_with_attach('В ответе SSE ожидали получить ключ data, но не нашли его', sse_result)
        actual_connect_id = sse_data.get('connect_id', None)
        assert isinstance(actual_connect_id, str), (
            f'В ответе SSE ожидали получить текстовое значение connect_id, '
            f'а получили: "{actual_connect_id}" типа "{type(actual_connect_id)}"'
        )
        actual_active_until = sse_data.get('active_until', None)
        assert isinstance(actual_active_until, int), (
            f'В ответе SSE ожидали получить числовое значение active_until, '
            f'а получили: "{actual_active_until}" типа "{type(actual_active_until)}"'
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_pin_games_in_category_blocks_mapping)
@allure.severity(severity_level='CRITICAL')
def test_pin_games_in_category_blocks(driver, config, lang, platform):
    game_id, category = 214025, 'casual'
    params = {'game-id': f'{game_id}:{category}'}
    category_href = f'/{driver.service_config.paths.category}/{category}'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, params=params))
        catalogue_page = CataloguePage(driver)
    soft = SoftAsserts()
    catalogue_page.soft_check_category_block_pin(soft_assert=soft)
    soft.assert_all()
    with allure.step(f'Проверка, что запиненный блок категории - {category} и он отображается первым'):
        category_titles = catalogue_page.get_visible_elements(CataloguePageLocators.FEED_SECTION_CATEGORIZED_TITLE)
        first_title_href = category_titles[0].get_attribute('href')
        assert category_href in first_title_href, (
            f'Ожидали, что href тайтла первого блока категории будет содержать {category_href} в ссылке, текущий результат {first_title_href}.'
            f'Проверить руками, что категория {category} запинена в каталоге и блок "Карточные" отображается первым'
        )
    with allure.step('Проверка пина игры на первом месте'):
        game_card_pos_one_id = catalogue_page.get_games_app_ids(config)[0]
        assert game_card_pos_one_id == game_id, 'ID первой игры в каталоге не совпал с первой игрой из запина'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize(
    'category_name, category_url_attr, expected_badges, badge_text_dict',
    [
        ('Top', 'TOP_GAMES_TAG', 'Топовая', TOP_BADGE_TEXT),
        ('New', 'NEW_CATEGORY', 'Новая игра"/"Новинка"(для приложений)', NEW_BADGE_TEXT),
    ],
    ids=[
        'Top',
        'New game',
    ],
)
@allure.description(test_displaying_badges_new_and_top_mapping)
def test_displaying_badges_new_and_top(
    driver, config, lang, platform, category_name, category_url_attr, badge_text_dict, expected_badges
):
    with allure.step(f'Открытие страницы категории "{category_name}"'):
        category_url = getattr(config, category_url_attr)
        driver.get(config.start_url(lang, url=category_url))
        catalogue_page = CataloguePage(driver)
        if category_name == 'New (Новые)':
            catalogue_page.scroll_screens(2)  # скролл нужен только для категории "Новые"

    with allure.step(f'Проверка, что на странице "{category_name}" отображается бейдж {expected_badges}'):
        badge_locator = insert_data_into_locator(CataloguePageLocators.GAME_CARD_BADGE, badge_text_dict[lang])
        catalogue_page.get_visible_elements(badge_locator)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_no_game_rating_in_category_new_mapping)
def test_no_game_rating_in_category_new(driver, config, platform):
    with allure.step('Открытие страницы категории "Новые"'):
        driver.get(config.start_url(url=config.NEW_CATEGORY))
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(1)
    with allure.step('Проверка, что на странице Новых игр нет рейтинга игр'):
        catalogue_page.wait_element_not_to_appear(CataloguePageLocators.GAME_CARD_QUALITY_BADGE)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_catalogue_game_rating_mapping)
def test_catalogue_game_rating(driver, config, platform):
    (high_rating_color, high_name), (low_rating_color, low_name) = get_expected_game_rating_color_per_service(
        driver.games_service
    )

    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Скролл страницы, чтобы попали игры разного рейтинга'):
        catalogue_page.scroll_down()
    high_quality_badge = catalogue_page.get_game_card_rating_high()
    with allure.step('Проверка зеленого игрового рейтинга и его значения больше 70'):
        high_score_number = int(high_quality_badge.text)
        assert high_score_number > 70, f'Для высокого рейтинга ожидали значение >70, получили: {high_score_number}'
        check_rating_color_values(high_quality_badge, expected_color=high_rating_color, color_name=high_name)
    low_quality_badge = catalogue_page.get_game_card_rating_low()
    with allure.step('Проверка серого игрового рейтинга и его значения меньше или равно 70'):
        low_score_number = int(low_quality_badge.text)
        assert 0 < low_score_number <= 70, (
            f'Для серого рейтинга ожидали значение <=70 и больше нуля, ' f'получили: {low_score_number}'
        )
        check_rating_color_values(low_quality_badge, expected_color=low_rating_color, color_name=low_name)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_feed_update_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_feed_update_button(driver, config, lang, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    set_network_connection(driver, config, offline_mode=True)
    with allure.step('Проверка наличия кнопки "Обновить" в фиде'):
        catalogue_page.scroll_down()
        update_button_locator = insert_data_into_locator(
            CataloguePageLocators.FEED_UPDATE_BUTTON_BY_TEXT, FEED_UPDATE_BUTTON[lang]
        )
        update_button = catalogue_page.get_visible_element(update_button_locator)
    set_network_connection(driver, config)
    with allure.step('Нажатие на кнопку "Обновить"'):
        update_button.click()
        catalogue_page.element_invisible(update_button_locator)
    catalogue_page.scroll_screens(2)
    soft = SoftAsserts()
    catalogue_page.soft_check_catalogue_feed_sections(soft, config, lang)
    soft.assert_all()
