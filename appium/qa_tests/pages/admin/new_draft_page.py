from locators.admin_dev_page_locators import AdminNewDevPageLocators
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
import allure


class NewDraftPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE, 10
        ), f'Не нашли элемент с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE}'

    @allure.step('Проверка ключевых элементов на странице создания аккаунта')
    def soft_check_elements_on_new_dev_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы создания аккаунта в админке (/create).
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_LOGO),
            f'Не нашли логотип с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_CREATE_APP_BUTTON),
            f'Не нашли кнопку "Добавить приложение" с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_CREATE_APP_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_ICON_CHAT),
            f'Не нашли кнопку чата с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_ICON_CHAT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_ICON_USER),
            f'Не нашли аватарку пользователя с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_ICON_USER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_PAGE_TITLE),
            f'Не нашли заголовок "Создание аккаунта разработчика" с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_PAGE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TEXT_INPUT_CONTROL),
            f'Не нашли инпут с именем разработчика с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TEXT_INPUT_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TEXT),
            f'Не нашли описание, как заполнять имя разработчика локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_BUTTON_CREATE),
            f'Не нашли кнопку "Создать" с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_BUTTON_CREATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_PAGE_COPYRIGHT_FOOTER),
            f'Не нашли футер  с копирайтом с локатором {AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_PAGE_COPYRIGHT_FOOTER}',
        )
