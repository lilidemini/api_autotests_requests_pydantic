from locators.admin_dev_page_locators import (
    AdminDevPageLocators,
    AdminDevPageUserMenuLocators,
    AdminApplicationsPageLocators,
    AdminPaginationLocators,
)
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
import allure


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            AdminDevPageLocators.DEV_ACCOUNT_PAGE
        ), f'Не нашли элемент с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE}'

    @allure.step('Проверка ключевых элементов на странице админки с приложениями')
    def soft_check_common_elements_on_dev_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы админки с приложениями (console/applications) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_LOGO),
            f'Не нашли логотип в шапке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APP_BUTTON),
            f'Не нашли кнопку "Приложения" в шапке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APP_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_PROFILE_BUTTON),
            f'Не нашли кнопку "Разработчики" с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_PROFILE_BUTTON}',
        )

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_ICON_USER),
            f'Не нашли аватарку пользователя с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_ICON_USER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_CREATE_APP_BUTTON),
            f'Не нашли кнопку "Добавить приложение" с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_CREATE_APP_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_SEARCH_INPUT_NAME),
            f'Не нашли инпут "Название" с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_SEARCH_INPUT_NAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_HEADER),
            f'Не нашли шапку с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_FILTERS),
            f'Не нашли фильтры с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_FILTERS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_STATUS),
            f'Не нашли заголовок столбца "Статус" в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_STATUS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_DATE),
            f'Не нашли заголовок столбца "Дата обновления" в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_DATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE),
            f'Не нашли табличку с приложениями с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE}',
        )

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW),
            f'Не нашли строку таблички с приложениями с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW}',
        )

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_NO_ICON),
            f'Не нашли строку с драфтом без иконки в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_NO_ICON}',
        )

        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_HOVER_TEXT_TITLE
            ),
            f'Не нашли описание игры в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_HOVER_TEXT_TITLE}',
        )

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DRAFT_LABEL),
            f'Не нашли пометку “Черновик” у игры в табличке с локатором{AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DRAFT_LABEL}',
        )

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DATE),
            f'Не нашли дату изменения игры в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DATE}',
        )

        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_STATUS_TYPE_CREATED
            ),
            f'Не нашли статус модерации игры в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_STATUS_TYPE_CREATED}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_FOOTER),
            f'Не нашли футер с копирайтом с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_FOOTER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_APP),
            f'Не нашли заголовок столбца "Приложения" в табличке с локатором {AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_APP}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DOCUMENTATION),
            f'Не нашли ссылку "Документация" с локатором {AdminDevPageLocators.DOCUMENTATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.FEEDBACK),
            f'Не нашли ссылку "Обратная связь" с локатором {AdminDevPageLocators.FEEDBACK}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.DEVELOPER_BLOG),
            f'Не нашли ссылку "Новости для разработчиков" с локатором {AdminDevPageLocators.DEVELOPER_BLOG}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageLocators.COMMUNITY),
            f'Не нашли ссылку "Telegram-сообщество" с локатором {AdminDevPageLocators.COMMUNITY}',
        )

    @allure.step('Открытие выпадающего меню с разделами админки в хедере')
    def open_dropdown_menu_in_header(self):
        self.find_element_and_click(AdminDevPageLocators.DROPDOWN_MENU_SWITCHER)
        self.get_visible_element(AdminDevPageLocators.DROPDOWN_MENU)

    @allure.step('Нажимаем кнопку "Профиль"')
    def click_profile_button(self):
        self.element_clickable(AdminDevPageLocators.DEV_ACCOUNT_PAGE_PROFILE_BUTTON).click()

    @allure.step('Нажимаем кнопку "Пользователи и доступ"')
    def click_linked_accounts_button(self):
        self.element_clickable(AdminDevPageLocators.DEV_ACCOUNT_PAGE_LINKED_ACCOUNTS).click()


class UserMenu(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDevPageUserMenuLocators.USER_MENU_POPUP
        ), f'Не нашли попап меню пользователя с локатором {AdminDevPageUserMenuLocators.USER_MENU_POPUP}'

    @allure.step('Проверка ключевых элементов меню пользователя')
    def soft_check_common_elements_on_user_menu(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов меню игры (открывается после клика на аватарку пользователя) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.switch_to_frame(AdminDevPageUserMenuLocators.USER_POPUP_FRAME)

        soft_assert.assert_true(
            self.is_element_present(AdminDevPageUserMenuLocators.USER_MENU_POPUP_LOGOUT),
            f'Не нашли кнопку "Сменить аккаунт" с локатором {AdminDevPageUserMenuLocators.USER_MENU_POPUP_LOGOUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageUserMenuLocators.USER_MENU_POPUP_RSYA),
            f'Не нашли кнопку "Личный кабинет в РСЯ" с локатором {AdminDevPageUserMenuLocators.USER_MENU_POPUP_RSYA}',
        )


class CommonAdminApplicationsPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.applications_list = self.get_visible_element(AdminApplicationsPageLocators.APPLICATIONS_LIST, timeout=20.0)
        self.search_input = self.get_visible_element(AdminApplicationsPageLocators.SEARCH_INPUT, timeout=10.0)

    @allure.step('Проверка пагинации в аккаунте разработчика и админа')
    def check_pagination(self):  # В тикете GAMESAUTOMATION-867 разделим проверки на несколько частей
        with allure.step('Проверка наличия таба пагинации'):
            num_in_url = 1
            expected_page_number = 2
            self.get_visible_element(AdminPaginationLocators.PAGINATION)
            self.scroll_to_bottom()
        with allure.step('Клик на кнопку Next'):
            self.element_clickable(AdminPaginationLocators.NEXT_BUTTON, timeout=10.0).click()
        with allure.step('Проверка, что страница и счетчик page-number в url обновились'):
            self.element_invisible(AdminApplicationsPageLocators.THROBBER, timeout=10.0)
            self.wait_string_in_url(f'page-number={num_in_url}', timeout=5.0)
        with allure.step('Проверка, что после клика число страницы на кнопке обновилось и кнопка активна'):
            selected_button = self.element_clickable(AdminPaginationLocators.SELECTED_BUTTON, timeout=10.0).text
            assert (
                int(selected_button) == expected_page_number
            ), f'После клика ожидали, что кнопка {expected_page_number} в табе пагинации станет активной'
        with allure.step('Клик на кнопку для возврата на первую страницу'):
            self.scroll_to_bottom()
            self.element_clickable(AdminPaginationLocators.BACK_BUTTON, timeout=10.0).click()
        with allure.step('Проверка, что страница и счетчик page-number в url обновились'):
            self.element_invisible(AdminApplicationsPageLocators.THROBBER, timeout=12.0)
            self.wait_string_in_url(f'page-number={num_in_url - 1}', timeout=5.0)
        with allure.step('Проверка, что после клика число страницы на кнопке обновилось и кнопка активна'):
            selected_button = self.get_visible_element(AdminPaginationLocators.SELECTED_BUTTON, timeout=10.0).text
            assert (
                int(selected_button) == expected_page_number - 1
            ), f'После клика ожидали, что кнопка {expected_page_number - 1} в табе пагинации станет активной'
