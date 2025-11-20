import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.skip_testing_entity import skip_test_for_old_browsers
from locators.main_page_locators import MainPageLocators
from data.services_config_data import ServiceNames
from pages.catalogue.tv_pages import TvCataloguePage
from data.user_agents.tv_user_agents_data import TV_USER_AGENT
from utilities.common.utils import set_user_agent, error_with_attach


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # tv only on yandex
@allure.description('Проверка href в заголовке каталога')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('name_tv_user_agent, tv_user_agent_data', TV_USER_AGENT.items())
def test_tv_header_logo_href(driver, config, name_tv_user_agent, tv_user_agent_data):
    skip_test_for_old_browsers(driver)
    expected_utm = 'utm_source=tv'
    expected_href = '/games/?'
    set_user_agent(config, driver, tv_user_agent_data)
    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url())
        tv_cat_page = TvCataloguePage(driver)
        tv_cat_page.wait_string_in_url(expected_utm, timeout=5)
    with allure.step(f'Проверяем href "{expected_href}" в заголовке каталога'):
        actual_href = tv_cat_page.get_visible_element(MainPageLocators.HEADER_GENERAL_LOGO).get_attribute('href')
        assert expected_href in actual_href, f'Фактический {actual_href} не содержит {expected_href}'
        assert expected_utm in actual_href, f'Фактический {actual_href} не содержит {expected_utm}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # tv only on yandex
@allure.description('Проверка отображения игр на странице каталога')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('name_tv_user_agent, tv_user_agent_data', TV_USER_AGENT.items())
def test_tv_feed(driver, config, name_tv_user_agent, tv_user_agent_data):
    skip_test_for_old_browsers(driver)
    with allure.step(f'Выставляем TV User Agent {name_tv_user_agent}'):
        set_user_agent(config, driver, tv_user_agent_data)
    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url())
        tv_cat_page = TvCataloguePage(driver)
    soft = SoftAsserts()
    tv_cat_page.soft_check_header_tv_elements(soft)
    soft.assert_all()
    results = tv_cat_page.get_search_feed_results()
    with allure.step('Проверка наличия игр в каталоге'):
        assert results, 'Не найдено ни одной игры на странице каталога'
    with allure.step('Проверка наличия названия у игр'):
        for game_name in results:
            assert game_name, error_with_attach('Нашлось пустое название игры в каталоге', results)
