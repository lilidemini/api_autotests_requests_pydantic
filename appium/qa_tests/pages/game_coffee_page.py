import allure

from pages.game_pages import CommonGamePage
from pages.currency.inapp_dialogue_pages import InAppDialogue
from utilities.common.utils import insert_data_into_locator
from locators.game_page_locators import GameCoffeeLocators, GamePageElements


class GameCoffeePage(CommonGamePage):

    @allure.step('Выбираем тестовый предмет')
    def choose_product_in_game_coffee(self, product):
        self.switch_to_frame(GamePageElements.GAME_FRAME)
        self.find_element_and_click(GameCoffeeLocators.OPEN_PAYMENTS_BTN)
        locator = insert_data_into_locator(GameCoffeeLocators.PRODUCT, product)
        self.find_element_and_click(locator)
        self.driver.switch_to.default_content()
        return InAppDialogue(self.driver)

    @allure.step('Проверяем что в игре отображается купленный продукт и проверяем остаток валюты в шапке')
    def get_bought_item_result_in_game_coffee(self, expected_purchase_item, expected_currency_amount):
        result = self.get_visible_element(GameCoffeeLocators.PURCHASE_RESULT).text
        self.driver.switch_to.default_content()
        currency_amount = self.get_amount_currency_balance()
        assert (
            expected_purchase_item in result
        ), f'Не нашли купленный предмет - {expected_purchase_item}. Отображается другой продукт - {result}'
        assert (
            expected_currency_amount == currency_amount
        ), f'В шапке не достаточно баланса после покупки, ожидали - {expected_currency_amount}, получили - {currency_amount}'
