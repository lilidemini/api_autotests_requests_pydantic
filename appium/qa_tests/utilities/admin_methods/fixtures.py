import allure
import pytest

from utilities.admin_methods.admin_methods import stop_promo_campaign
from locators.admin_dev_page_locators import AdminDraftPagePromoCampaignLocators, AdminDraftPageABExperimentLaunch
from pages.admin.application_page import EditingCreatedPromoCampaign, AppPageABTestIcons


@pytest.fixture
def stop_active_promo_campaign(config, driver):
    """Фикстура, чтобы остановить застрявшую в статусе "Активна" промокампанию"""

    yield
    page_promo = EditingCreatedPromoCampaign(driver)
    active_status = page_promo.driver.find_elements(*AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_STATUS_ACTIVE)
    if active_status:
        stop_promo_campaign(page_promo)


@pytest.fixture
def remove_active_ab_exp(config, driver):
    """Фикстура, чтобы закрыть застрявшую запущенную заявку на AB-эксперимент"""

    yield
    ab_exp_page = AppPageABTestIcons(driver)
    stop_button = ab_exp_page.driver.find_elements(*AdminDraftPageABExperimentLaunch.STOP_BUTTON)
    if stop_button:
        with allure.step('Останавливаем эксперимент'):
            stop_button[0].click()
            ab_exp_page.element_clickable(AdminDraftPageABExperimentLaunch.BUTTON_OK).click()
        with allure.step('Закрываем заявку'):
            close_button = ab_exp_page.get_visible_element(AdminDraftPageABExperimentLaunch.CLOSE_BUTTON)
            ab_exp_page.scroll_to_click(close_button)
            ab_exp_page.element_clickable(AdminDraftPageABExperimentLaunch.BUTTON_OK).click()
