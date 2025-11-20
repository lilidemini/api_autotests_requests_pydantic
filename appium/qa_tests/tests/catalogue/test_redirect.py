import allure
import pytest

from data.langs_domains import DEFAULT_LANGS_WITH_RTL
from data.redirs_const import REDIRECTIONS_DATA_TAG_500
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from mapping.catalogue.redirect_mapping import (
    test_redirect_from_the_eu_domains_eng_browser_mapping,
    test_redirect_from_igrotok_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.string_methods import remove_last_slash, replace_expected_url_path_by_service_config
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import check_redirect_from_different_domains


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize(
    'source_path, fragment, query_params',
    [
        ('category/action/', None, None),
        ('promos/', None, None),
        ('category/new/', 'app=187515', None),
        ('user/', None, {'from': 'navigation'}),
        ('tag/tag_500/', None, None),
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Редиректы на страницы каталога')
@allure.severity(severity_level='CRITICAL')
def test_redirects_slash_usual(driver, config, lang, source_path, fragment, query_params, platform):
    source = replace_expected_url_path_by_service_config(driver, source_path)
    with allure.step(f'Открываем страницу "{source}"'):
        url = (
            ServiceURLBuilder(config)
            .set_lang_query_params(lang=lang)
            .add_path_segment(source_path)
            .set_fragment(fragment)
            .add_query_params(query_params)
        )
        if lang == 'ar':
            # для RTL проверяем языковую директорию
            url.set_lang_directory(lang)
        url = url.build()
        driver.get(url)
    if fragment:
        with allure.step('Проверяем параметры URL игры'):
            assert (
                f'/new{"?" if "?" in url else ""}' in driver.current_url
            ), f'В урле {driver.current_url} нет параметра /new'
            assert '#app=' in driver.current_url, f'В урле {driver.current_url} нет параметра #app='
    else:
        with allure.step('Проверяем URL'):
            if 'tag_500' in source:
                assert (
                    f'{driver.service_config.paths.tag}/{REDIRECTIONS_DATA_TAG_500[driver.games_service][lang]}'
                    in driver.current_url
                ), f'В урле {driver.current_url} для {lang} языка нет параметра {REDIRECTIONS_DATA_TAG_500[driver.games_service][lang]}'
            else:
                assert (
                    remove_last_slash(source) in driver.current_url
                ), f'В урле {driver.current_url} нет параметра {source}'

    with allure.step('Проверяем, что URL не изменился'):
        assert (
            driver.current_url.replace('?debug-mode=1', '')[-1] != '/'
        ), f'URL не должен был измениться. Ожидаем {url}, получили {driver.current_url}/'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Redirects to catalogue_pages without last slash')
@allure.severity(severity_level='CRITICAL')
def test_redirects_slash_main_catalogue_url(driver, config, lang, platform):
    with allure.step('Открываем мобильную версию страницы каталога игр и убираем в конце урла "/"'):
        url = remove_last_slash(config.start_url(lang, url=config.MAIN_URL, straight=True if lang == 'ar' else False))
        driver.get(url)

    # очищаем URL от query параметров, чтобы можно было проверять основные пути в ссылке
    actual_url_cleaned_params = ServiceURLBuilder(config, url=driver.current_url).remove_all_query_params().build()
    if lang == 'ar':
        with allure.step('Проверяем на RTL доменах, что URL не изменился (не должно быть последнего слеша)'):
            assert (
                actual_url_cleaned_params[-1] != '/'
            ), f'Основа URL не должна была измениться с {url} на {actual_url_cleaned_params} (проверить /)'
    else:
        with allure.step('Проверяем URL без языковой директории, что URL изменился (должен быть последний слеш)'):
            assert (
                actual_url_cleaned_params[-1] == '/'
            ), f'Основа URL не изменилась с {url} на ссылку с последним слешем (проверить / в пути)'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only Yandex scenario
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_redirect_from_the_eu_domains_eng_browser_mapping)
@allure.severity(severity_level='CRITICAL')
def test_redirect_from_the_eu_domains_eng_browser(driver, config, platform):
    custom_tld = 'fr'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.MAIN_URL, custom_tld=custom_tld))
        catalogue_page = CataloguePage(driver)
    check_redirect_from_different_domains(driver, catalogue_page, custom_tld)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only Yandex scenario
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Редирект с EU локали на com домен')
@allure.severity(severity_level='CRITICAL')
def test_redirect_from_the_eu_countries_eng_browser(driver, config, platform):
    lang_dir = 'fr'
    with allure.step('Открытие страницы каталога'):
        driver.get(ServiceURLBuilder(config, url=config.MAIN_URL_COM).set_lang_directory(lang_dir).build())
    catalogue_page = CataloguePage(driver)
    check_redirect_from_different_domains(driver, catalogue_page, lang_dir)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only Yandex scenario
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_redirect_from_igrotok_mapping)
@allure.severity(severity_level='CRITICAL')
def test_redirect_from_igrotok(driver, config, platform):
    skip_test_by_env(
        config,
        ['crowdtest', 'prestable', 'testing'],
        reason='Данный тест написан для прода сознательно '
        'так как наиболее честное тестирование апстрима возможно именно в проде'
        'поломка в крауде не будет означать поломку в проде'
        'дополнительная информация в тикете GAMES-23901',
    )
    with allure.step('Открытие игротока'):
        driver.get(config.start_url(url=config.IGROTOK_URL))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_url_equal_expected(url='https://yandex.ru/games/')
