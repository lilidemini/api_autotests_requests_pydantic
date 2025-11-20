import allure
import pytest
from retry import retry
from selenium.common.exceptions import TimeoutException

from pages.advertisement.sticky_banner_base_pages import BaseStickyBanner
from locators.external_elements_locators import UtilityLocators
from locators.game_page_locators import GamePageLocators
from locators.sticky_banner_locators import StickyBannerLocators
from utilities.common.adv_helpers import assert_adv_is_opened


class StickyBannerDesktop(BaseStickyBanner):
    locator = StickyBannerLocators.STICKY_BANNER

    @allure.step('Ожидание загрузки sticky рекламы')
    def wait_for_sticky_banners_loaded(self, google_ad=False, mock=False):
        ya_sticky_locator = StickyBannerLocators.STICKY_BANNER_YANDEX
        google_sticky_locator = StickyBannerLocators.STICKY_BANNER_GOOGLE
        if not google_ad:
            self.sticky_locator = ya_sticky_locator
            self.sticky_banners = self.get_visible_element(self.sticky_locator, 15)
        else:
            self.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE_SPINNER, 45)
            self.sticky_locator = StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED if mock else google_sticky_locator
            try:
                self.sticky_banners = self.element_clickable(self.sticky_locator, 25)
            except TimeoutException:
                try:
                    self.element_clickable(ya_sticky_locator)
                    pytest.fail('Появилась реклама Яндекс')
                except TimeoutException:
                    try:
                        self.element_clickable(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)
                        pytest.fail('Стики не схлопнулись, но рекламы нет никакой')
                    except TimeoutException:
                        pytest.fail('Стики схлопнулись')

    @allure.step('Проверка контента sticky рекламы')
    def check_sticky_not_empty(self):
        assert self.sticky_banners.find_elements(
            *UtilityLocators.ALL_INNER_ELEMENTS
        ), 'Не нашли контента в sticky рекламе!'

    @allure.step('Клик по стики рекламе и проверка открытия новой вкладки')
    @retry(TimeoutException, tries=3, delay=2, logger=None)  # delay для ожидания прогрузки контента рекламы
    def click_sticky_with_retries_and_check_adv_tab(self, config):
        self.click_element_offset(self.sticky_banners, x_offset=100, y_offset=50)
        assert_adv_is_opened(self.driver, config, self)
