import allure
import pytest
from retry import retry
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

from pages.advertisement.sticky_banner_base_pages import BaseStickyBanner
from locators.sticky_banner_locators import StickyBannerLocators
from utilities.common.adv_helpers import assert_adv_is_opened
from utilities.infra.device_settings import get_device_type


class StickyBannerMobile(BaseStickyBanner):
    locator = StickyBannerLocators.STICKY_BANNER

    @allure.step('Ожидание загрузки sticky рекламы')
    def wait_for_sticky_banners_loaded(self, google_ad=False, specific_google_locator=None, mock=False):
        _, portrait_orientation = get_device_type(self.driver.test_name)
        if portrait_orientation:
            google_sticky_locator = (
                StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED_MOBILE_PORTRAIT
                if mock
                else StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_PORTRAIT
            )
            ya_sticky_locator = StickyBannerLocators.STICKY_BANNER_YANDEX
        else:
            google_sticky_locator = (
                StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED_MOBILE_LANDSCAPE
                if mock
                else StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE
            )
            ya_sticky_locator = StickyBannerLocators.STICKY_BANNER_LANDSCAPE

        if specific_google_locator:
            # в случае если нужно передать особенный локатор для международной рекламы, например, со спец.расположением
            google_sticky_locator = specific_google_locator

        if not google_ad:
            self.sticky_locator = ya_sticky_locator
            self.sticky_banners = self.get_visible_element(self.sticky_locator, 15)
        else:
            self.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE_SPINNER, 50)
            self.sticky_locator = google_sticky_locator

            try:
                self.sticky_banners = self.element_clickable(self.sticky_locator, 25)
            except (TimeoutException, StaleElementReferenceException):
                try:
                    self.get_visible_element(ya_sticky_locator, timeout=15)
                    pytest.fail('Появилась реклама Яндекс')
                except TimeoutException:
                    pytest.fail('Стики схлопнулись')

    @allure.step('Клик по стики рекламе и проверка открытия новой вкладки')
    @retry(TimeoutException, tries=2, delay=2, logger=None)  # delay для ожидания прогрузки контента рекламы
    def click_sticky_with_retries_and_check_adv_tab(self, config):
        self.click_element_offset(self.sticky_banners, x_offset=25, y_offset=25)
        assert_adv_is_opened(self.driver, config, self)
