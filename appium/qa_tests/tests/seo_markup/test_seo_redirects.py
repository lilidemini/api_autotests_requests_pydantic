"""Модуль, в котором описаны все тесты, связанные с редиректами
в рамках проверок seo-функциональности. Для крауд-окружения большинство
тестов скипнуто из-за технических ограничений, связанных с паспортными редиректами и любые проверки
в таком окружении получаются недостоверными"""

import allure
import pytest
from dataclasses import asdict

from data.games import LANGS_FOR_CHECK_DIR, GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS
from data.redirs_const import REDIRECT_DATA_DIFF_TAGS, REDIRECTIONS_DATA_TAG_500
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES
from mapping.seo_redirects_mapping import (
    test_redirect_from_the_eu_domains_eng_browser_mapping,
    test_redirect_from_the_ru_domain_ru_browser_mapping,
    test_seo_redirects_catalogue_page_mapping,
    test_redirect_from_language_subdirectories_to_cis_domains_mapping,
    test_redirect_with_dot_after_tld_mapping,
    test_tag_redirect_to_pages_mapping,
    test_dir_accessibility_for_int_services_mapping,
    test_seo_tag_slug_lang_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.developer_pages import DeveloperPage
from pages.game_pages import GamePage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import (
    define_verify,
    check_redirect,
    check_redirect_from_different_domains,
    get_expected_lang,
)
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.seo.seo_helpers import (
    get_status_code_for_url_with_dot,
    add_dot_after_domain,
    form_expected_url_to_redirect,
    get_site_navigation_elements_urls,
)

EXPECTED_STATUS_CODE = 301  # Код, который мы по дефолту ожидаем в редиректах
REASON_MESSAGE = (
    'Данный тест не проходится на крауде и крауд-пулл стендах из-за множественных и непредсказуемых '
    'промежуточных редиректов паспорта при открытии стенда'
)


@allure.description('Редирект со страницы разработчика с параметром name на страницу с id разработчика')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_seo_developer_redirect(driver, config, platform):
    lang = get_expected_lang(driver)
    developer = {'name': 'TapLabGames'}
    developer_id = 2271

    url = (
        ServiceURLBuilder(config)
        .add_path_segment('developer')
        .set_lang_query_params(lang=lang)
        .add_query_params(params=developer)
        .build()
    )

    with allure.step('Открываем страницу разработчика с параметром вида /developer?name='):
        driver.get(url)
        dev_page = DeveloperPage(driver)
    with allure.step('Проверяем, что в урле случился редирект и параметра name больше нет'):
        dev_page.wait_url_does_not_include('name')
    with allure.step('Проверяем, что в урле есть id разработчика'):
        expected_str = f'developer/{developer_id}'
        dev_page.wait_string_in_url(expected_str)
    if 'crowdtest' in url:  # скип добавил здесь для уверенности, что тест зафиксирует баг, если сломаются шаги выше
        pytest.skip('Редиректы на крауде проверить пока не представляется возможным')
    check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description('Редирект с языковой директории удаленного языка на com домен')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # Только для Яндекса, так как по GAMES-23084 языковые
# директории выпиливались только на yandex.com
@pytest.mark.parametrize('lang', ['no', 'mr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_deleted_lang_redirect(driver, config, lang, platform):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    with allure.step(f'Открываем каталог с удаленной языковой директорией {lang}'):
        url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory(lang).build()
        driver.get(url)
    with allure.step(f'Проверяем, что открылся каталог и в нем нет строки {lang}'):
        catalog_page = CataloguePage(driver)
        catalog_page.wait_string_in_url(config.MAIN_URL_COM)
        catalog_page.wait_url_does_not_include(f'{lang}')
    check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description('Редирект с языковой директории несуществующего языка на com домен')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # На яндексе для выпиленных европейских языков
# решили оставить 302
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['fr', 'hr'])
def test_euro_langs_redirect_to_302(driver, config, lang, platform):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    expected_status_code = 302
    with allure.step(f'Открываем каталог с удаленной языковой директорией {lang}'):
        url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory(lang).build()
        driver.get(url)
        catalog_page = CataloguePage(driver)
    with allure.step(f'Проверяем, что в каталоге нет строки {lang}'):
        catalog_page.wait_string_in_url(config.MAIN_URL_COM)
        catalog_page.wait_url_does_not_include(f'{lang}')
    check_redirect(url, expected_status_code=expected_status_code, verify=define_verify(config))


@allure.description('Отсутствие редиректа с параметром lang несуществующего языка (игнорирование параметра lang)')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # Языковые параметры были удалены только для Яндекса
@pytest.mark.parametrize('tld', ['ru', 'com'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_invalid_lang_in_param_redirect(driver, config, tld, platform):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    expected_status_code = 200
    invalid_lang = 'frfr'
    with allure.step(f'Открываем каталог с невалидным языковым параметром lang={invalid_lang}'):
        url = ServiceURLBuilder(config).set_tld(tld).add_query_params(lang=invalid_lang).build()
        driver.get(url)
        catalog_page = CataloguePage(driver)
        catalog_page.wait_string_in_url(ServiceURLBuilder(config).set_tld(tld).build())
    check_redirect(url, expected_status_code=expected_status_code, verify=define_verify(config))


@allure.description('Редирект, если в урле двойные слэши')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_double_slash_redirect(driver, config, lang, platform):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    with allure.step('Открываем каталог с двойным слэшами в урле'):
        expected_url = (
            ServiceURLBuilder(config)
            .set_game_path(GAME_1212_APP_ID)
            .set_tld('ru' if lang == 'ru' else driver.service_config.main_international_tld)
            .remove_all_query_params()
            .build()
        )
        url = (
            ServiceURLBuilder(config)
            .add_path_segment(f'/{driver.service_config.paths.app}//{GAME_1212_APP_ID}')
            .set_lang_query_params(lang=lang)
            .build()
        )
        driver.get(url)
        game_page = GamePage(driver)
    with allure.step('Проверяем, что в урле нет двойных слэшей'):
        game_page.wait_string_in_url(expected_url)
    check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description(test_redirect_with_dot_after_tld_mapping)
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # TODO Добавить и другие сервисы после GAMES-30920
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_redirect_with_dot_after_tld(driver, config, lang, platform):
    skip_test_by_env(
        config,
        ['pull', 'crowdtest', 'games-test', 'prestable'],
        reason='Этот тест можно пройти только на продакшене так как на тестинговый и крауд балансеры не пропускают урлы'
        ' с точкой после tld. На крауде скипнуты все тесты с редиректами',
    )

    with allure.step('Открываем каталог с точкой в конце урла'):
        base_url = config.start_url(url=config.MAIN_URL) if lang == 'ru' else config.start_url(url=config.MAIN_URL_COM)
        url = add_dot_after_domain(base_url)
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что в урле больше нет точки в конце'):
        catalogue_page.wait_string_in_url(base_url)
        catalogue_page.wait_url_does_not_include(url)
    status_code = get_status_code_for_url_with_dot(url)
    with allure.step(f'Проверяем, что с урла с точкой в конце произошел редирект с кодом {EXPECTED_STATUS_CODE}'):
        assert status_code == EXPECTED_STATUS_CODE, (
            f'Ожидали код редиректа {EXPECTED_STATUS_CODE}, '
            f'получили {status_code}. Нужно проверить редирект вручную'
        )


@allure.description('Редирект с языковой директории ru на yandex.ru/games')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only yandex check
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_redirect_to_yandex_ru_from_com(driver, config, platform):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    with allure.step('Открываем каталог с языковой директорией ru'):
        url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory('ru').build()
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что в урле произошел редирект на ru домен'):
        catalogue_page.wait_string_in_url('yandex.ru/games')
    check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description('Редирект с национальных доменов на com, а также исключительные ситуации для СНГ доменов')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # У международных сервисов нет национальных доменов, поэтому тест
# только для Яндекса
@pytest.mark.parametrize('tld, lang', [('az', 'az'), ('md', ''), ('com.tr', ''), ('by', ''), ('kz', ''), ('uz', '')])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_tld_redirect(driver, config, tld, lang, platform):
    """Пояснение, что тут происходит:
    В этом тесте проверяется редирект с национальных доменов yandex.az, yandex.md и yandex.com.tr на com,
    а также, что с некоторых СНГ(CIS) доменов (by, kz, uz) и com.tr редирект, наоборот, не происходит"""

    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)

    cis_domains_and_tr = ['by', 'kz', 'uz', 'com.tr']
    expected_status_code = EXPECTED_STATUS_CODE if tld not in cis_domains_and_tr else 200
    url = config.start_url(custom_tld=tld)

    with allure.step(f'Открываем каталог в {tld} домене'):
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что произошел редирект на com для не-СНГ домена'):
        expected_url_non_cis_domain = (
            ServiceURLBuilder(config, url=config.MAIN_URL_COM)
            .set_lang_directory(lang)
            .remove_all_query_params()
            .build()
        )

        catalogue_page.wait_string_in_url(url if tld in cis_domains_and_tr else expected_url_non_cis_domain)
    check_redirect(url, expected_status_code=expected_status_code, verify=define_verify(config))


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # this locale case and redicrect only for yandex
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_redirect_from_the_eu_domains_eng_browser_mapping)
def test_redirect_from_the_eu_domains_eng_browser(driver, config, platform):
    custom_tld = 'fr'
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.GAME_URL_1212, custom_tld=custom_tld))
        game_page = GamePage(driver)
    check_redirect_from_different_domains(driver, game_page, custom_tld)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # this locale case and redicrect only for yandex
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Редирект с EU локали на com домен')
def test_redirect_from_the_eu_countries_eng_browser(driver, config, platform):
    game_id = '96458'
    lang_dir = 'fr'
    with allure.step('Открытие страницы игры'):
        driver.get(
            ServiceURLBuilder(config, url=config.MAIN_URL_COM)
            .set_lang_directory(lang_dir)
            .set_game_path(game_id)
            .build()
        )
        game_page = GamePage(driver)
    check_redirect_from_different_domains(driver, game_page, lang_dir)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # this locale case and redicrect only for yandex
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_redirect_from_the_ru_domain_ru_browser_mapping)
def test_redirect_from_the_ru_domain_ru_browser(driver, config, platform):
    lang_dir = 'ru'
    game_id = '96458'
    with allure.step('Открытие страницы игры'):
        url = (
            ServiceURLBuilder(config, url=config.MAIN_URL_COM)
            .set_lang_directory(lang_dir)
            .set_game_path(game_id)
            .build()
        )
        driver.get(url)
        game_page = GamePage(driver)
    check_redirect_from_different_domains(driver, game_page, lang_dir)
    if 'crowdtest' in url:
        pytest.skip('Редиректы на крауде проверить пока не представляется возможным')
    check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # this locale case and redicrect only for yandex
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_seo_redirects_catalogue_page_mapping)
def test_seo_redirects_catalogue_page(driver, config, platform):
    lang_ru = 'ru'
    expected_url = ServiceURLBuilder(config).remove_all_query_params().build()
    url = ServiceURLBuilder(config).set_lang_directory(lang_ru).set_lang_query_params(lang='en').build()
    with allure.step(f'Открываем страницу  {url}'):
        driver.get(url)
    with allure.step(f'Проверяем редирект на {lang_ru} домен'):
        actual_url = driver.current_url
        assert '.com' not in actual_url, f'Не сработал редирект на {lang_ru}, остался урл {actual_url}'
        assert (
            expected_url in actual_url
        ), f'URL "{actual_url}" не содержит ожидаемый "{expected_url}" (проверить слеши)'


@allure.description('Редирект на канонический урл с кодом 301')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS, 'tr'])
def test_canonical_url_redirect(driver, config, lang):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    for tag_url in ['tag_500', '500']:
        url = ServiceURLBuilder(config).set_lang_query_params(lang=lang).set_tag_path(tag_url)
        if lang == 'tr':
            # для tr проверяем языковую директорию
            url.set_lang_directory(lang)
        url = url.build()
        check_redirect(url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description(test_redirect_from_language_subdirectories_to_cis_domains_mapping)
@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('lang', ['be', 'kk', 'uz'])
def test_redirect_from_language_subdirectories_to_cis_domains(driver, config, lang):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    expected_url = form_expected_url_to_redirect(config, lang)
    main_page_url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory(lang).build()
    category_path = 'kids'

    with allure.step(f'Открытие страницы каталога с языковой поддиректорией {lang}'):
        driver.get(config.start_url(url=main_page_url))
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_url_equal_expected(expected_url)
    check_redirect(main_page_url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))

    with allure.step(f'Открытие страницы категории с языковой поддиректорией {lang}'):
        category_page_url = ServiceURLBuilder(config, url=main_page_url).set_category_path(category_path).build()
        driver.get(category_page_url)
        catalogue_page = CataloguePage(driver)
    expected_category_page_url = ServiceURLBuilder(config, url=expected_url).set_category_path(category_path).build()
    catalogue_page.wait_url_equal_expected(expected_category_page_url)
    check_redirect(category_page_url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description(test_tag_redirect_to_pages_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize(
    'lang_dir, tag, expected_path',
    [
        ('', 'education_693', 'category'),
        ('', 'mobile_171', 'tag'),
        ('ar', 'mobile_171', 'tag'),
    ],
    ids=['to_category', 'to_tag', 'to_tag_ar_dir'],
)
def test_tag_redirect_to_pages(driver, config, lang_dir, tag, expected_path):
    default_expected_page = REDIRECT_DATA_DIFF_TAGS[tag].get(
        ServiceNames.YANDEX
    )  # на случай одинаковых данных между сервисами
    expected_data = REDIRECT_DATA_DIFF_TAGS[lang_dir][tag] if lang_dir else REDIRECT_DATA_DIFF_TAGS[tag]
    expected_page = expected_data.get(driver.games_service, default_expected_page)
    main_url = config.MAIN_URL_COM if lang_dir else config.MAIN_URL
    initial_url = ServiceURLBuilder(config, url=main_url).set_lang_directory(lang_dir).set_tag_path(tag).build()
    service_config_paths = asdict(driver.service_config.paths)
    if driver.games_service in [ServiceNames.WOWSPIELE, ServiceNames.JUEGOCASA]:
        # для этих сервисов редирект из языковой директории ведет в основной язык
        lang_dir = ''
    service_expected_path = service_config_paths.get(expected_path)
    expected_redirected_url = (
        ServiceURLBuilder(config, url=main_url)
        .set_lang_directory(lang_dir)
        .add_path_segment(f'{service_expected_path}/{expected_page}')
        .remove_all_query_params()
        .build()
    )

    with allure.step(f'Открытие страницы тега {tag}'):
        driver.get(initial_url)
    with allure.step(f'Проверяем, что сработал редирект на {expected_redirected_url}'):
        CataloguePage(driver).wait_url_equal_expected(expected_redirected_url)
        if 'crowdtest' not in expected_redirected_url:
            # на крауде не можем проверить редирект из-за авторизации
            check_redirect(initial_url, expected_status_code=EXPECTED_STATUS_CODE, verify=define_verify(config))


@allure.description(test_dir_accessibility_for_int_services_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(ServiceNames.PLAYHOP, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize(
    'page_class, game_id', [(CataloguePage, None), (GamePage, 96458)], ids=['main_page', 'game_page']
)
def test_dir_accessibility_for_int_services(driver, config, page_class, game_id):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    lang = LANGS_FOR_CHECK_DIR[driver.games_service]

    start_url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory(lang)
    if page_class == GamePage:
        start_url = start_url.set_game_path(game_id)
    start_url = start_url.build()
    with allure.step(f'Открытие страницы в {lang} директории '):
        driver.get(start_url)
        page = page_class(driver)
        page.wait_url_equal_expected(start_url)
    check_redirect(start_url, expected_status_code=200, verify=define_verify(config))


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)  # нет селектора на других доменах
@allure.description(test_seo_tag_slug_lang_mapping)
@allure.severity(severity_level='NORMAL')
def test_seo_tag_slug_lang(driver, config):
    with allure.step('Открытие страницы тега со слагом'):
        lang = driver.service_config.default_int_lang
        driver.get(
            ServiceURLBuilder(config)
            .set_tag_path(REDIRECTIONS_DATA_TAG_500[driver.games_service][lang])
            .set_lang_query_params(lang)
            .build()
        )
        expected_tag_slug = REDIRECTIONS_DATA_TAG_500[driver.games_service]['ar']
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    with allure.step('Проверяем, что слаг тега зависит от локализации'):
        assert (
            expected_tag_slug not in driver.current_url
        ), f'Нашли слаг AR тега {expected_tag_slug}, на не AR домене {driver.current_url}'
        catalogue_page.select_sidebar_lang(lang_name='اَلْعَرَبِيَّةُ')
        assert (
            expected_tag_slug in driver.current_url
        ), f'Не нашли слаг AR тега {expected_tag_slug}, на AR домене {driver.current_url}'


@allure.description('Проверка урлов секции SiteNavigationElement из seo скрипта')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('page', ['categories', 'tags'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_check_site_navigation_elements_urls(driver, config, lang, platform, page):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    with allure.step('Открытие страницы категории/тега'):
        pages = config.NOVELS_URL if page == 'categories' else config.HELLO_KITTY_TAG_URL
        driver.get(config.start_url(lang=lang, url=pages))
    urls = get_site_navigation_elements_urls(driver)
    assert urls, 'Не нашли ссылки в SiteNavigationElement'
    with allure.step('Проверяем что полученные ссылки отдают 200'):
        for url in urls:
            check_redirect(url, expected_status_code=200, verify=define_verify(config))
