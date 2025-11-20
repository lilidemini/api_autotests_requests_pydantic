import allure
from retry import retry
from selenium.common import TimeoutException, ElementNotInteractableException

from data.adv_data import InterstitialAdvType
from data.adv_fullscreen_basic_data import INT_ADV_TYPES_BY_LOCATOR, RU_ADV_TYPES_BY_LOCATOR
from locators.adv_locators import InterstitialLocators
from locators.promo_locators import PromoOnboardingLocators
from pages.advertisement.google_instream_page import GoogleInstream
from pages.base_pages import BasePage


class FullScreenModal(BasePage):

    @retry(TimeoutException, tries=8, logger=None)
    def get_interstitial_adv_type(self):
        default_timeout = 1
        if self.driver.is_proxy_run or 'AdvMock' in self.driver.current_url:
            # международные типы рекламы доступны только с прокси или моками
            default_timeout = 0.3  # небольшое время ожидания для ретраев
            for locator, adv_type in INT_ADV_TYPES_BY_LOCATOR.items():
                if self.is_element_visible(locator, timeout=default_timeout):
                    return adv_type

        for locator, adv_type in RU_ADV_TYPES_BY_LOCATOR.items():
            if self.is_element_visible(locator, timeout=default_timeout):
                return adv_type
        raise TimeoutException('Не отобразился ни один из известных типов interstitial рекламы')

    def get_expected_rsya_adv_type(self):
        """Определение типа ожидаемой РФ рекламы в зависимости от платформы (обычная РСЯ или PCODE)"""
        return InterstitialAdvType.PCODE if self.driver.is_mobile else InterstitialAdvType.RSYA

    @retry((TimeoutException, ElementNotInteractableException), tries=5, logger=None)
    def simple_close_adv(self, close_locator, timeout=5):
        self.element_clickable(close_locator, timeout)
        self.click_retry(close_locator)
        self.element_invisible(close_locator, timeout)

    @allure.step('Закрыть отображаемую {adv_type} interstitial рекламу')
    def close_adv_by_type(self, adv_type: InterstitialAdvType):
        match adv_type:
            case InterstitialAdvType.INSTREAM:
                instream_adv = GoogleInstream(self.driver)
                instream_adv.wait_countdown_and_close()
            case InterstitialAdvType.GOOGLE:
                self.simple_close_adv(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE)
            case InterstitialAdvType.ADSENSE:
                self.simple_close_adv(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE, timeout=20)
            case InterstitialAdvType.PROMO:
                close_locator = (
                    PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE
                    if self.driver.is_mobile
                    else PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON
                )
                self.find_element_and_click(close_locator)
            case InterstitialAdvType.PCODE:
                self.simple_close_adv(InterstitialLocators.FULLSCREEN_ADV_PCODE_CLOSE)
            case InterstitialAdvType.RSYA:
                self.element_clickable(InterstitialLocators.MODAL_AD_CROSS_UNITED, timeout=1)
                self.simple_close_adv(InterstitialLocators.MODAL_AD_CROSS_UNITED)
            case _:
                raise ValueError(f'Неизвестный тип рекламы: {adv_type}')

    @allure.step('Кликаем по interstitial Adsense и проверяем редирект')
    @retry(TimeoutException, tries=2, logger=None)  # помогает если контент рекламы не успел прогрузиться
    def click_on_the_adsense_interstitial_ad(self, config):
        """
        Метод нужен для клика в разные interstitial Adsense
        """
        adsense_ad = self.get_visible_element(InterstitialLocators.ADSENSE_FULLSCREEN_ADV)
        try:
            with allure.step('Пробуем кликнуть по первому типу рекламы'):
                x_offset, y_offset = (17, 19) if self.driver.is_mobile else (1118, 251)
                self.click_element_offset(adsense_ad, x_offset=x_offset, y_offset=y_offset)
                self.wait_url_does_not_include(config.MAIN_URL)
        except TimeoutException:
            with allure.step('Пробуем кликнуть по второму типу рекламы'):
                x_offset, y_offset = (17, 70) if self.driver.is_mobile else (855, 196)
                self.click_element_offset(adsense_ad, x_offset=x_offset, y_offset=y_offset)
                self.wait_url_does_not_include(config.MAIN_URL)
