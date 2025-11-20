from locators.admin_dev_page_locators import (
    AdminDevPageProfileLocators,
    NewProfilePageLocators,
    NewProfileDocumentsTabLocators,
)
from pages.base_pages import BasePage
from data.admin_data import (
    EXPECTED_ROW_NAMES_REFUSAL_OFFER,
    TESTING_EXPECTED_ROWS_REFUSAL_OFFER,
    EXPECTED_ROW_NAMES,
    PRESTABLE_EXPECTED_ROWS_REFUSAL_OFFER,
    PRESTABLE_EXPECTED_ROWS,
    TESTING_EXPECTED_ROWS,
)
import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts


class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDevPageProfileLocators.LANGUAGE_BUTTON_SELECT
        ), f'Не нашли кнопку выбора языка с локатором {AdminDevPageProfileLocators.LANGUAGE_BUTTON_SELECT}'

    @allure.step('Проверка ключевых элементов профиля разработчика')
    def soft_check_common_elements_on_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы Профиля (/console/developer/) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.ADDITIONAL_INPUT),
            f'Не нашли инпут "Дополнитльный email" с локатором {AdminDevPageProfileLocators.ADDITIONAL_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.TELEGRAM_INPUT),
            f'Не нашли инпут "Телеграмм" с локатором {AdminDevPageProfileLocators.TELEGRAM_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.LOGO_BUTTON),
            f'Не нашли кнопку "Выбрать файл" в блоке с логотипом с локатором {AdminDevPageProfileLocators.LOGO_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.DEV_BUTTON),
            f'Не нашли ссылку на разработчика с локатором {AdminDevPageProfileLocators.DEV_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.ACCEPT_BUTTON),
            f'Не нашли кнопку "Применить" с локатором {AdminDevPageProfileLocators.ACCEPT_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageProfileLocators.DECLINE_BUTTON),
            f'Не нашли кнопку "Отказаться" с локатором {AdminDevPageProfileLocators.DECLINE_BUTTON}',
        )

    @allure.step('Проверка элементов на странице профиля')
    def check_profile_page_elements(self, page):
        expected_keys, expected_values = self.check_profile_page_offer_checkbox(page)

        actual_row_names_text = []
        actual_row_values_text = []

        profile_table_row_names = self.get_present_elements(AdminDevPageProfileLocators.PROFILE_TABLE_ROW_NAMES)
        profile_table_row_values = self.get_present_elements(AdminDevPageProfileLocators.PROFILE_TABLE_ROW_VALUES)

        assert profile_table_row_names, 'Отсутствуют элементы-ключи в таблице'
        assert profile_table_row_values, 'Отсутствуют элементы-значения в таблице'
        assert len(profile_table_row_names) == len(profile_table_row_values), 'Количество строк таблицы не совпало'

        for elem in profile_table_row_names:
            actual_row_names_text.append(elem.text)
        for elem in profile_table_row_values:
            actual_row_values_text.append(elem.text)

        assert (
            expected_keys == actual_row_names_text
        ), f'Списки \n{expected_keys}\n не совпали \n{actual_row_names_text}'
        assert (
            expected_values == actual_row_values_text
        ), f'Списки \n{expected_values}\n не совпали \n{actual_row_values_text}'

    @allure.step('Проверка наличия чекбокса оффера в таблице "Страница разработчика" на странице профиля')
    def check_profile_page_offer_checkbox(self, page):
        """Метод для проверки чекбокса оффера. Возвращает элементы таблицы в зависимости от чекбокса"""

        try:
            page.get_visible_element(AdminDevPageProfileLocators.OFFER_CHECKBOX)
            expected_values = (
                PRESTABLE_EXPECTED_ROWS if 'prestable' in page.driver.current_url else TESTING_EXPECTED_ROWS
            )
            expected_keys = EXPECTED_ROW_NAMES
        except:
            expected_values = (
                PRESTABLE_EXPECTED_ROWS_REFUSAL_OFFER
                if 'prestable' in page.driver.current_url
                else TESTING_EXPECTED_ROWS_REFUSAL_OFFER
            )
            expected_keys = EXPECTED_ROW_NAMES_REFUSAL_OFFER
        return expected_keys, expected_values

    @allure.step('Проверка включения темной темы кликом')
    def check_switch_dark_theme(self):
        self.scroll_down()
        with allure.step('Кликаем в radio-кнопку темной темы'):
            dark_theme_button = self.get_present_element(AdminDevPageProfileLocators.DARK_THEME_BUTTON)
            self.click_through(dark_theme_button)
            assert (
                dark_theme_button.get_attribute('aria-checked') == 'true'
            ), 'Проверить руками почему кнопка темной темы не стала активной'
        with allure.step('Проверяем, что темная тема в админке включилась'):
            self.get_visible_element(AdminDevPageProfileLocators.DARK_THEME_MODE)


class NewProfilePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_visible(
            NewProfilePageLocators.DOCUMENTS_TAB,
        ), f'Не нашли элемент с локатором {NewProfilePageLocators.DOCUMENTS_TAB}'

    @allure.step('Открытие таба "Юридический профиль"')
    def open_legal_tab(self):
        self.find_element_and_click(NewProfilePageLocators.LEGAL_PROFILE_TAB)
        self.get_visible_element(NewProfilePageLocators.LEGAL_PROFILE_TAB_TITLE)

    @allure.step('Открытие таба "Реквизиты"')
    def open_details_tab(self):
        self.find_element_and_click(NewProfilePageLocators.DETAILS_TAB)
        self.get_present_element(NewProfilePageLocators.DETAILS_TAB_CONTENT)  # таб пока пуст

    @allure.step('Открытие таба "Документы"')
    def open_documents_tab(self):
        self.find_element_and_click(NewProfilePageLocators.DOCUMENTS_TAB)
        self.get_visible_element(NewProfilePageLocators.DOCUMENTS_TAB_CONTENT)


class NewProfileDocumentsTab(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_visible(
            NewProfilePageLocators.DOCUMENTS_TAB_CONTENT
        ), f'Не нашли элемент с локатором {NewProfilePageLocators.DOCUMENTS_TAB_CONTENT}'

    @allure.step('Проверка ключевых элементов таба "Документы" на новой странице профиля')
    def soft_check_elements_in_documents_tab_for_new_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов в табе "Документы" на новой странице профиля.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(NewProfileDocumentsTabLocators.AGREEMENT_TAB),
            f'Не нашли таб "Договор" {NewProfileDocumentsTabLocators.AGREEMENT_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(NewProfileDocumentsTabLocators.FINANCIAL_DOCUMENTS_TAB),
            f'Не нашли таб "Финансовые документы" с локатором {NewProfileDocumentsTabLocators.FINANCIAL_DOCUMENTS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(NewProfileDocumentsTabLocators.SUCCESS_STATE),
            f'Не нашли статус "Подписана" в таблице таба "Договор" с локатором {NewProfileDocumentsTabLocators.SUCCESS_STATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(NewProfileDocumentsTabLocators.AGREEMENT_MODULE),
            f'Не нашли таблицу договора в табе "Договор" с локатором {NewProfileDocumentsTabLocators.AGREEMENT_MODULE}',
        )
        soft_assert.assert_true(
            self.is_element_present(NewProfileDocumentsTabLocators.NUMBER_OF_AGREEMENT),
            f'Не нашли номер договора в таблице таба "Договор" с локатором {NewProfileDocumentsTabLocators.NUMBER_OF_AGREEMENT}',
        )
