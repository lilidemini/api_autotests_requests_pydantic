import allure
import pytest


@pytest.fixture
@allure.step('Открываем каталог на сайте партнера (дистрибуция)')
def open_distribution_catalogue(driver, config, pytestconfig):
    """
    Фикстура подготавливает куки и настройки для открытия сайта партнера с нужным стендом Игр
    """
    driver.get(config.start_url())
    driver.get(config.DISTRIB_PARTNER_URL)
