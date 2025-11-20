import allure
import pytest

from utilities.common.utils import error_with_attach, set_lang_param
from data.langs_domains import DEFAULT_LANGS_WITH_RTL
from data.manifest import MANIFEST_DATA
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from utilities.common.manifest_methods import get_manifest_content, form_url, get_manifest_icon_errors


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка параметров bundle и lang в Url манифеста')
@allure.severity(severity_level='CRITICAL')
def test_check_manifest_url(driver, pytestconfig, config, lang, platform):
    if lang == 'en' and pytestconfig.getoption('--games_browser', default='chrome') == 'yabro':
        pytest.skip(f'Проверка "{lang}" не работает в ЯБро из-за by Accept-Language header')

    with allure.step('Открытие каталога в нужной локали'):
        driver.get(form_url(config, lang))
        catalogue_page = CataloguePage(driver)
    manifest_url = catalogue_page.get_manifest_url()
    with allure.step('Проверка параметров bundle и lang в Url манифеста'):
        assert (
            f'bundle={platform}' in manifest_url
        ), f'Некорректный параметр bundle в Url, полученный url={manifest_url}'
        assert (
            f'lang={lang}' in manifest_url
        ), f'Параметр lang в урле не найден или некорректен, полученный url={manifest_url}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка name, short_name и description в манифесте')
@allure.severity(severity_level='CRITICAL')
def test_check_catalogue_manifest_content(driver, config, lang, platform):
    manifest_data = MANIFEST_DATA[driver.games_service][lang]
    with allure.step('Открытие каталога в нужной локали'):
        driver.get(form_url(config, lang))
        catalogue_page = CataloguePage(driver)
    manifest_url = catalogue_page.get_manifest_url()
    new_manifest_url = set_lang_param(manifest_url, lang)
    with allure.step('Кладем json по урлу манифеста в словарь'):
        json_content = get_manifest_content(driver, new_manifest_url, lang)
        name, short_name, description = (
            json_content.get('name'),
            json_content.get('short_name'),
            json_content.get('description'),
        )
    with allure.step('Проверка соответствия параметров name, short_name, description их эталонам'):
        assert name == manifest_data['name'], f'Параметр name некорректен, в name получили {name}'
        assert (
            short_name == manifest_data['short_name']
        ), f'Параметр short_name некорректен, в short_name получили {short_name}'
        assert (
            description == manifest_data['description']
        ), f'Параметр description не найден или некорректен, в description получили {description}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка корректности Url иконок в манифесте')
@allure.severity(severity_level='CRITICAL')
def test_check_catalogue_manifest_icon_urls(driver, config, lang, platform):
    with allure.step('Открытие каталога в нужной локали'):
        driver.get(form_url(config, lang))
        catalogue_page = CataloguePage(driver)
    manifest_url = catalogue_page.get_manifest_url()
    json_content = get_manifest_content(driver, manifest_url, lang)
    with allure.step('Открываем каждую иконку и смотрим ответ'):
        error_list = get_manifest_icon_errors(json_content, config)
        assert len(error_list) == 0, error_with_attach('Получили ошибки в ссылках на иконки', error_list)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка параметров bundle и lang в Url манифеста на странице игры')
@allure.severity(severity_level='CRITICAL')
def test_check_game_manifest_url(driver, config, lang, platform):
    with allure.step('Открытие игры в нужной локали'):
        driver.get(form_url(config, lang, is_game=True))
        game_page = GamePage(driver)
    manifest_url = game_page.get_game_manifest_url()
    with allure.step('Проверка параметров bundle и lang в Url манифеста'):
        assert (
            f'bundle={platform}' in manifest_url
        ), f'Некорректный параметр bundle в Url, полученный url={manifest_url}'
        assert (
            f'lang={lang}' in manifest_url
        ), f'Параметр lang в урле не найден или некорректен, полученный url={manifest_url}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка name, short_name и description в манифесте на странице игры')
@allure.severity(severity_level='CRITICAL')
def test_check_game_manifest_content(driver, config, lang, platform):
    with allure.step('Открытие игры в нужной локали'):
        driver.get(form_url(config, lang, is_game=True))
        game_page = GamePage(driver)
    manifest_url = game_page.get_game_manifest_url()
    description = get_manifest_content(driver, manifest_url, lang).get('description', False)
    with allure.step('Проверяем содержимое манифеста на отсутствие пустых параметров'):
        assert description, f'Параметр description пустой или отсутствует, парсинг вернул значение {description}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*DEFAULT_LANGS_WITH_RTL, 'tr'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка корректности Url иконок в манифесте на странице игры')
@allure.severity(severity_level='CRITICAL')
def test_check_game_manifest_icon_urls(driver, config, lang, platform):
    with allure.step('Открытие игры в нужной локали'):
        driver.get(form_url(config, lang, is_game=True))
        game_page = GamePage(driver)
    manifest_url = game_page.get_game_manifest_url()
    json_content = get_manifest_content(driver, manifest_url, lang)
    with allure.step('Открываем каждую иконку и смотрим ответ'):
        error_list = get_manifest_icon_errors(json_content, config)
        assert len(error_list) == 0, error_with_attach('Получили ошибки в ссылках на иконки', error_list)
