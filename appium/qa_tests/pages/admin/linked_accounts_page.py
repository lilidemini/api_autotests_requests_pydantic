from pages.base_pages import BasePage
from locators.admin_dev_page_locators import AdminLinkedAccountsLocators
import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts


class LinkedAccountsPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminLinkedAccountsLocators.LINKEDACCOUNTS_TITLE
        ), f'Не нашли заголовок "Пользователи и доступ" с локатором {AdminLinkedAccountsLocators.LINKEDACCOUNTS_TITLE}'

    @allure.step('Проверка ключевых элементов страницы Пользователи и доступ')
    def soft_check_common_elements_on_linked_accounts_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы Пользователи и доступ (/console/linked-accounts) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminLinkedAccountsLocators.LINKEDACCOUNTS_TABLE),
            f'Не нашли таблицу пользователей с локатором {AdminLinkedAccountsLocators.LINKEDACCOUNTS_TABLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminLinkedAccountsLocators.LINKEDACCOUNTS_BUTTON),
            f'Не нашли кнопку "Добавить нового пользователя" с локатором {AdminLinkedAccountsLocators.LINKEDACCOUNTS_BUTTON}',
        )
