import allure

from data.services_config_data import ServiceNames
from utilities.common.utils import insert_data_into_locator
from utilities.distribution.utils import update_href_in_web_element
from locators.external_website_page_locators import ExternalWebsitePageLocators
from pages.base_pages import BasePage


class ExternalPage(BasePage):
    """PageObject for any external websites"""

    @allure.step('Подменить URL в ссылке и открыть из поискового движка')
    def open_games_from_search_engine(self, replacement_url: str):
        search_locator = insert_data_into_locator(
            ExternalWebsitePageLocators.LINK_FROM_SEARCH, self.driver.games_service
        )
        link_to_be_changed = self.get_present_element(search_locator)
        update_href_in_web_element(self.driver, link_to_be_changed, replacement_url)
        self.click_through(link_to_be_changed)
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step('Извлечь ref url перед переходом по ссылке')
    def get_ref_url(self, config) -> str:
        current_url = self.driver.current_url
        search_domain = current_url.split('search')[0]
        if (
            'yandex' in search_domain
            and self.driver.games_service == ServiceNames.YANDEX
            and config.ENV == 'production'
        ):
            return current_url
        else:
            return search_domain

    @allure.step('Закрываем всплывающий попап паспорта на сайте партнёра')
    def close_passport_popup_on_distrib_site(self):
        frame = self.driver.find_elements(*ExternalWebsitePageLocators.PASSPORT_POPUP_FRAME)
        if frame:
            self.switch_to_frame(frame[0])
            self.get_visible_element(ExternalWebsitePageLocators.PASSPORT_AUTH_POPUP_CLOSE_BUTTON).click()
            self.driver.switch_to.default_content()
