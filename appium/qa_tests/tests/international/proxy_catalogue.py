import allure
import pytest

from data.services_config_data import DEFAULT_SERVICE_LIST
from pages.error_pages import ErrorPage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('При переходе на категорию "Казино" отдается 404 ошибка')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_casino_catalogue_category_404(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Переходим на категорию Казино'):
        driver.get(config.start_url(lang=lang, url=config.CASINO_URL))
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
    error_page.check_404_page_texts(lang=lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('При переходе на окно с инфой об игре из категории "Казино" отдается 404 ошибка')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_casino_game_info_disclaimer_404(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Открываем страницу с информацией о Казино игре в каталоге'):
        driver.get(config.start_url(lang=lang, url=config.GAME_INFO_WITH_CASINO))
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
    error_page.check_404_page_texts(lang=lang)
