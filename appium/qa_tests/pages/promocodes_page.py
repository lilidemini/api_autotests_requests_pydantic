import allure

from utilities.common.utils import insert_data_into_locator
from data.promocodes import CANCEL_BUTTON_TEXTS, OPEN_GAME_BUTTON_TEXTS
from pages.base_pages import BasePage
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from locators.promocodes_locators import PromocodesLocators


class Promocodes(BasePage):

    @allure.step('Клик на кнопку "Использовать" в попапе ввода промокода')
    def click_promocodes_using_button(self):
        promocode_using_button = self.get_visible_element(PromocodesLocators.PROMOCODES_POPUP_BUTTON)
        self.hover_element(promocode_using_button)  # для стабильности клика
        self.click_through_action(promocode_using_button)

    @allure.step('Получение элемента ввода промокодов')
    def get_promocodes_input_element(self):
        return self.get_visible_element(PromocodesLocators.PROMOCODES_INPUT)

    @allure.step('Ввод промокода в поле ввода')
    def enter_promocode(self, promocode):
        self.get_promocodes_input_element().send_keys(promocode)

    @allure.step('Клик на кнопку "Активировать"')
    def click_promocodes_activate_button(self):
        promocode_open_game_button_locator = insert_data_into_locator(
            PromocodesLocators.PROMOCODES_OPEN_GAME_BUTTON, OPEN_GAME_BUTTON_TEXTS[self.driver.games_service]
        )
        promocode_activate_button = self.get_visible_element(PromocodesLocators.PROMOCODES_MODAL_ACTIVATE_BUTTON)
        self.hover_element(promocode_activate_button)  # для стабильности клика
        self.click_through_action(promocode_activate_button)
        self.element_invisible(PromocodesLocators.PROMOCODES_MODAL_REPAYMENT_STEP, timeout=7.0)
        with allure.step('Проверяем что отображается модальное окно с кнопкой "Открыть игру"'):
            self.get_visible_element(promocode_open_game_button_locator)

    @allure.step('Клик на кнопку "Открыть игру"')
    def click_promocodes_open_game_button(self):
        promocode_open_game_button_locator = insert_data_into_locator(
            PromocodesLocators.PROMOCODES_OPEN_GAME_BUTTON, OPEN_GAME_BUTTON_TEXTS[self.driver.games_service]
        )
        promocode_open_game_button = self.get_visible_element(promocode_open_game_button_locator)
        self.hover_element(promocode_open_game_button)  # для стабильности клика
        self.click_through_action(promocode_open_game_button)

    @allure.step('Клик на кнопку "Отмена"')
    def click_promocodes_cancel_button(self):
        promocode_cancel_button_locator = insert_data_into_locator(
            PromocodesLocators.PROMOCODES_MODAL_CANCEL_BUTTON, CANCEL_BUTTON_TEXTS[self.driver.games_service]
        )
        promocode_cancel_button = self.get_visible_element(promocode_cancel_button_locator)
        self.hover_element(promocode_cancel_button)  # для стабильности клика
        self.click_through_action(promocode_cancel_button)

    @allure.step('Клик на крестик закрытия')
    def click_promocodes_modal_close_button(self):
        promocode_modal_close_button = self.get_visible_element(PromocodesLocators.PROMOCODES_MODAL_CLOSE_BUTTON)
        self.hover_element(promocode_modal_close_button)  # для стабильности клика
        self.click_through_action(promocode_modal_close_button)

    @allure.step('Клик за пределы модального окна промокодов')
    def click_promocodes_modal_background_close_button(self):
        promocode_modal_close_button = self.get_visible_element(PromocodesLocators.PROMOCODES_MODAL)
        self.click_element_offset(promocode_modal_close_button, x_offset=300, y_offset=100)

    @allure.step('Активация промокода в меню на странице игры')
    def activate_promocode_on_game_page(self, config, promocode):
        game_page = GamePage(self.driver)
        game_page.close_guard_dialogue()
        if self.driver.is_mobile:
            sticky = StickyBannerMobile(self.driver)
        else:
            sticky = StickyBannerDesktop(self.driver)
        sticky.wait_for_sticky_banners_loaded()
        game_page.click_menu_button()
        game_page.click_promocodes_button_in_game_page_menu()
        self.check_promocode_activation(config, promocode)

    @allure.step('Проверка, что после активации промокода на отключение рекламы sticky не показываются в 1212')
    def check_promocode_activation(self, config, promocode):
        self.enter_promocode(promocode)
        self.click_promocodes_using_button()
        self.click_promocodes_activate_button()
        self.click_promocodes_open_game_button()
        if config.GAME_URL_1212 not in self.driver.current_url:
            self.switch_to_window(1)
            if self.driver.is_mobile:  # необходимо для установки мобильного эмулятора
                self.driver.refresh()
            game_page = GamePage(self.driver)
            game_page.close_guard_dialogue()
            assert config.GAME_URL_1212 in self.driver.current_url
        else:
            self.element_invisible(PromocodesLocators.PROMOCODES_MODAL)
        game_page = GamePage(self.driver)
        game_page.check_no_sticky_is_displayed()
