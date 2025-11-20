import time
import allure
from native.locators.start_screen_locators import StartScreenLocators
from webview.pages.base_pages import BasePage


class StartScreenPages(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Клик на кнопку "Играть сейчас" на стартовом экране приложения')
    def click_start_screen_button(self):
        self.element_clickable(
            StartScreenLocators.PLAY_NOW_BUTTON, timeout=45.0
        ).click()  # timeout увеличен так как велком-скрину нужно время на загрузку
