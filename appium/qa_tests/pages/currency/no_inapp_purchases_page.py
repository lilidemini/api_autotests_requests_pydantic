from locators.purchase_dialogue_locators import InAppPurchasedDialogueLocators
from utilities.metrika.request_and_metrika import get_request_sent_with_retries
from locators.external_elements_locators import FailedInappWindowLocators
from pages.base_pages import BasePage
import allure


class NoInAppPurchasesPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            FailedInappWindowLocators.FAILED_INAPP_WINDOW
        ), f'Не нашли попап с ошибкой внутриигровых покупок {FailedInappWindowLocators.FAILED_INAPP_WINDOW}'

    @staticmethod
    def check_correct_status_code(driver):
        expected_request, expected_code = 'sdk/v1/purchases/app/products', 404

        response = get_request_sent_with_retries(
            driver, expected_request_url=expected_request, sleep_time=0.1, retries=150, expected_code=expected_code
        )
        assert response, 'Не получили запрос с отсутствием внутриигровых покупок'
        status_code = response.get('status')
        assert status_code == expected_code, f'Получили неожиданный код ответа: {status_code} вместо {expected_code}'

    @allure.step('Нажимаем на кнопку "Попробовать снова"" и проверяем отображение окна оплаты')
    def click_try_again_and_check_balance_popup(self):
        self.find_element_and_click(FailedInappWindowLocators.TRY_AGAIN_BUTTON)
        self.get_visible_element(InAppPurchasedDialogueLocators.INAPP_DIALOGUE)
