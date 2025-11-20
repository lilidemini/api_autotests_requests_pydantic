import datetime
import time
from retry import retry

from utilities.common.utils import upload_file
from locators.admin_dev_page_locators import (
    AdminDraftPageApplicationMetricsInapTabLocators,
    AdminDraftPageApplicationPurchasesTabLocators,
    AdminDraftPageApplicationAdsTabLocators,
    AdminDraftPageApplicationLeaderboardsTabLocators,
    AdminDraftPageApplicationReviewsTabLocators,
    AdminDraftPageApplicationSettingsTabLocators,
    AdminMetricsLocators,
    AdminDraftPageApplicationPromotionsTabLocators,
    AdminDraftPagePublishDraftLocators,
    AdminDraftPageApplicationPanelLocators,
    AdminDraftPageABExperimentLaunch,
    AdminFlagsTabLocators,
    AdminDraftPageFrameLocators,
    AdminDraftPagePromoCampaignLocators,
    AdminExperimentsTabLocators,
    AdminDraftPageBuildExpLaunch,
)
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
import allure
from selenium.common.exceptions import TimeoutException
import pytest


class AppPageTabPurchasesWithoutPurchases(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Проверка ключевых элементов таба "Инап-покупки" для приложения без созданных покупок')
    def soft_check_common_elements_on_draft_purchases_tab_purchase_without_inap(
        self, locator_purchases_button, soft_assert: SoftAsserts
    ):
        """Метод, для проверки ключевых элементов таба 'Инап-покупки' без покупок (#application-test-purchases) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(locator_purchases_button),
            f'Не нашли кнопку "Подключить монетизацию"(престейбл)/"Добавить инап"(тестинг) с локатором {locator_purchases_button}',
        )
        soft_assert.assert_true(
            self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TABLE),
            f'Нашли таблицу с покупками с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TABLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_BANNER),
            f'Не нашли блок "Добавьте инап-покупки в свою игру и зарабатывайте больше" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_BANNER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_CARD),
            f'Не нашли блок "Почему вашей игре нужны инапы" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_CARD}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_DOC),
            f'Не нашли ссылку на документацию с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_DOC}',
        )


class AppPageTabPurchasesWithPurchases(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Проверка ключевых элементов таба "Инап-покупки" в табе "Инап" для приложения с покупками')
    def soft_check_common_elements_on_draft_purchases_tab_purchase(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Инап-покупки' в 1212! с покупками (#application-test-purchases) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_SETTINGS_TAB),
            f'Не нашли таб "Настройки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_SETTINGS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_PRICES_TAB),
            f'Не нашли таб "Цены в странах и регионах" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_PRICES_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TABLE),
            f'Не нашли таблицу с покупками с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TABLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CONTROLS),
            f'Не нашли контрол Язык и + рядом с таблицей с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CONTROLS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_UPLOAD),
            f'Не нашли кнопку загрузки CSV-файла с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_UPLOAD}',
        )
        soft_assert.assert_true(
            self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_BANNER),
            f'Нашли блок "Добавьте инап-покупки в свою игру и зарабатывайте больше", а не должны были, с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WELCOME_BANNER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_BUTTON_MORE),
            f'Не нашли кнопку с тремя точками с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_BUTTON_MORE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_STATUS_ALLOW),
            f'Не нашли статус разрешения покупок с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_STATUS_ALLOW}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_DOC),
            f'Не нашли ссылку на документацию с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_DOC}',
        )

    @allure.step('Проверка кнопок скачивания в табе "Инап" для приложения с покупками')
    def soft_check_common_buttons_on_draft_purchases_tab_purchase(self, soft_assert: SoftAsserts):
        """Метод, для проверки кнопок скачивания в табе "Инап" в 1212! с покупками (#application-test-purchases) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_SAMPLE),
            f'Не нашли кнопку "Скачать пример" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_SAMPLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_DOWNLOAD),
            f'Не нашли кнопку "Скачать таблицу инапов" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_DOWNLOAD}',
        )

    @allure.step('Проверка ключевых элементов таба "Инап-покупки" в табе "Настройки" для приложения с покупками')
    def soft_check_common_elements_on_draft_purchases_tab_settings(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_OBJECT_FOR_INPUT),
            f'Не нашли инпут "Логин на сервисах Яндекса" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_OBJECT_FOR_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_OBJECT_FOR_BUTTON),
            f'Не нашли кнопку "Добавить" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_OBJECT_FOR_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_SIGNITURE),
            f'Не нашли секретный ключ с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_SIGNITURE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_VAT_STATUS),
            f'Не нашли подсказку "Покупки облагаются НДС" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_VAT_STATUS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_TEST_USERS),
            f'Не нашли подсказку "Список логинов для тестовых покупок" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_TEST_USERS}',
        )

    @allure.step(
        'Проверка ключевых элементов таба "Инап-покупки" в табе "Цены в странах и регионах" для приложения с покупками'
    )
    def soft_check_common_elements_on_draft_purchases_tab_prices(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_PRICE_DOWNLOAD),
            f'Не нашли кнопку "Скачать полную таблицу" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_PRICE_DOWNLOAD}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_PRICE_TABLE),
            f'Не нашли таблицу стоимости Янов в разных странах с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_PRICE_TABLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_YAN_INPUT),
            f'Не нашли инпут для вычисления стоимости с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_YAN_INPUT}',
        )

    @allure.step('Проверка того, что окно покупки открывается')
    def open_inap(self):
        self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_BUTTON_PLUS).click()
        self.get_present_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW)

    @allure.step('Открытие окна покупки при клике в таблице')
    def open_inap_by_click_in_table(self, inap_locator):
        self.scroll_screens(1)
        self.element_clickable(inap_locator).click()
        self.get_present_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW)

    @allure.step('Проверка того, что окно покупки закрывается нажатием на кнопку Отмена')
    def close_inap_by_click_cancel_button(self):
        self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_CANCEL_BUTTON).click()
        self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW, timeout=10.0)

    @allure.step('Проверка того, что окно покупки закрывается нажатием на кнопку Добавить')
    def close_inap_by_click_submit_button(self):
        self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_SUBMIT_BUTTON).click()
        self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW)

    @allure.step('Проверка того, что покупка успешно создается')
    def submit_inap(self):
        self.open_inap()
        with allure.step('Заполнение обязательных полей, кроме тайтла на английском, в окне покупки'):
            input_text = '999'
            for locator_in_inap_window in [
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_ID,
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_TITLE_RU,
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_PRICE,
            ]:
                field_in_inap_window = self.get_visible_element(locator_in_inap_window)
                field_in_inap_window.send_keys(input_text)
        with allure.step('Заполнение тайтла на английском в окне покупки'):
            self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_TAB_EN).click()
            title_en = self.get_visible_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_TITLE_EN)
            title_en.send_keys(input_text)
        self.close_inap_by_click_submit_button()

    @allure.step('При наличии активной покупки — удаляем её')
    def delete_active_inap(self):
        if self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP):
            self.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP)

    @allure.step('Получить элемент инпута загрузки иконки инапа')
    def get_upload_inap_icon_button_element(self, icon_locator):
        return self.get_present_element(icon_locator, 10)

    @allure.step('Загрузка иконки инапа')
    def upload_icon_inap(self, icon_locator):
        with allure.step('Загрузка иконки инапа'):
            path_to_inap_icon = './data/admin_draft_files/inap_icon.png'
            button_inap_icon_attach_control = self.get_upload_inap_icon_button_element(icon_locator)
            upload_file(button_inap_icon_attach_control, path_to_inap_icon)
        with allure.step('Проверка того, что иконка загрузилась'):
            self.element_invisible(
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_THROBBER, timeout=15.0
            )
            self.get_visible_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_FILE_ATTACH)

    @allure.step('Удаление дефолтной иконки, если не найден алерт')
    def prepare_tab_without_default_icon(self):
        if not self.driver.find_elements(*AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_ALERT_DEFAULT_ICON):
            self.switch_to_settings_tab()
            self.delete_icon_inap()
            self.switch_to_inap_tab()

    @allure.step('Открытие таба Настройки в Инап-покупки')
    def switch_to_settings_tab(self):
        settings_tab = self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_SETTINGS_TAB)
        self.scroll_to_click(settings_tab)

    @allure.step('Открытие таба Инап в Инап-покупки')
    def switch_to_inap_tab(self):
        self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP_TAB).click()

    @allure.step('Подсчет количества иконок')
    def get_len_inap(self):
        return len(self.driver.find_elements(*AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_ICON))

    @allure.step('Удаление иконки инапа')
    def delete_icon_inap(self):
        with allure.step('Удаление иконки инапа нажатием на крестик'):
            self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_FILE_DELETE).click()
            self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_FILE_ATTACH)

    @allure.step('Проверка того, что покупка успешно удаляется нажатием на кнопку Удалить')
    def delete_inap(self, inap_locator):
        self.open_inap_by_click_in_table(inap_locator)
        with allure.step('Нажатие на кнопку удаления в окне покупки'):
            self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_DELETE_BUTTON).click()
        with allure.step('Подтверждение удаления в окне покупки'):
            self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_BUTTON_OK).click()
        with allure.step('Проверка, что окно покупки закрыто и покупка удалена'):
            self.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW)
            self.element_invisible(inap_locator)

    @allure.step('Получить элемент инпута загрузки CSV')
    def get_upload_csv_button_element(self):
        return self.get_present_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_BUTTON, 10)

    @allure.step('Загрузка CSV файла с 2 покупками')
    def upload_csv(self):
        with allure.step('Загрузка CSV файла'):
            button_csv_attach_control = self.get_upload_csv_button_element()
            self.click_through(button_csv_attach_control)
            path_to_csv = './data/admin_draft_files/main_sample_2.csv'
            upload_file(button_csv_attach_control, path_to_csv)
        with allure.step('Проверка того, что покупки импортировались'):
            self.get_visible_element(
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_CONFIRM_DIALOG, timeout=10.0
            )
            self.element_clickable(
                AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_CSV_CONFIRM_DIALOG_IMPORT_BUTTON
            ).click()
            self.get_visible_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TOASTER)
        with allure.step('Проверка того, что покупка появилась в таблице'):
            self.get_present_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP1_FROM_CSV)

    @allure.step('Проверка блока "Статистика РСЯ"')
    def check_block_rsy_statistics(self):
        pull_or_prestable_config = 'pull' in self.driver.current_url or 'prestable' in self.driver.current_url
        expected_locator = (
            AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_BUTTON
            if pull_or_prestable_config
            else AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_LINKS
        )
        self.get_visible_element(expected_locator)


class AppPageTabLeaderboards(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_APPLICATION_OBJECT
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_APPLICATION_OBJECT}'

    @allure.step('Проверка ключевых элементов таба "Лидерборды"')
    def soft_check_common_elements_on_leaderboard_tab(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Лидерборды' в черновике (#leaderboards) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_APPLICATION_OBJECT_TITLE
            ),
            f'Не нашли заголовок "Добавление лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_APPLICATION_OBJECT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TECHNICAL_NAME_TITLE
            ),
            f'Не нашли заголовок "Техническое название лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TECHNICAL_NAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TECHNICAL_NAME_INPUT
            ),
            f'Не нашли инпут "Техническое название лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TECHNICAL_NAME_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_LOCALIZED_NAME_TITLE
            ),
            f'Не нашли заголовок '
            f'"Локализованное отображение название лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_LOCALIZED_NAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_ALL_BUTTONS),
            f'Не нашли ни одной кнопки добавления локализации лидерборда с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_ALL_BUTTONS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_DISPLAYED_NAME_TITLE_RU
            ),
            f'Не нашли заголовок '
            f'"[ru] Отображаемое название лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_DISPLAYED_NAME_TITLE_RU}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_DISPLAYED_NAME_INPUT
            ),
            f'Не нашли инпут "[ru] Отображаемое название лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_DISPLAYED_NAME_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BASIC_LEADERBOARD_TITLE
            ),
            f'Не нашли заголовок "Основной лидерборд" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BASIC_LEADERBOARD_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BASIC_LEADERBOARD_CHECKBOX
            ),
            f'Не нашли чек-бокс "Является ли основным лидерборд" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BASIC_LEADERBOARD_CHECKBOX}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_TITLE
            ),
            f'Не нашли заголовок "Тип лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_NUMERIC
            ),
            f'Не нашли чек-бокс "numeric" в блоке "Тип лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_NUMERIC}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_TIME
            ),
            f'Не нашли чек-бокс "time" в блоке "Тип лидерборда" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_TIME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_TITLE),
            f'Не нашли заголовок "Направление сортировки" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_RADIOBOX_DESCENDING
            ),
            f'Не нашли чек-бокс "по убыванию" в блоке "Направление сортировки"с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_RADIOBOX_DESCENDING}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_RADIOBOX_ASCENDING
            ),
            f'Не нашли чек-бокс "по возрастанию" в блоке '
            f'"Направление сортировки"с локаторомс локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SORTING_RADIOBOX_ASCENDING}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SCORE_OFFSET_TITLE
            ),
            f'Не нашли заголовок "Размер десятичной части счета" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SCORE_OFFSET_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SCORE_OFFSET_INPUT
            ),
            f'Не нашли инпут "Размер десятичной части счета" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_SCORE_OFFSET_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BUTTON_SAVE),
            f'Не нашли кнопку "Сохранить" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_BUTTON_SAVE}',
        )

    def get_all_add_localization_buttons(self):
        return self.get_visible_elements(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_ALL_BUTTONS)


class AppPageTabReviews(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_OBJECT
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_OBJECT}'

    @allure.step('Проверка ключевых элементов таба "Отзывы"')
    def soft_check_common_elements_on_tab_reviews(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба отзывы черновика игры (#application-reviews) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_ESTIMATES_TITLE),
            f'Не нашли заголовок "Оценки" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_ESTIMATES_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_ESTIMATES_KEY),
            f'Не нашли текст "Оценка игры" в блоке "Оценки" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_ESTIMATES_KEY}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_TITLE),
            f'Не нашли заголовок "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_VALUE),
            f'Не нашли значение поля "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_HINT),
            f'Не нашли подсказку '
            f'"Здесь вы можете оставить официальный ответ на отзывы игроков" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_HINT}',
        )


class AppPageTabSettings(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB_TITLE
        ), f'Не нашли заголовок "Правила для CSP" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB_TITLE}'

    @allure.step('Проверка ключевых элементов таба "Настройки"')
    def soft_check_common_elements_on_settings_tab(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Настройки' в черновике (#settings) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.REASON_OBJECT),
            f'Не нашли блок "Причина использования хостов" с локатором {AdminDraftPageApplicationSettingsTabLocators.REASON_OBJECT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.REASON_TITLE),
            f'Не нашли заголовок "Причина использования хостов" с локатором {AdminDraftPageApplicationSettingsTabLocators.REASON_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.HOST_OBJECT),
            f'Не нашли блок "Хосты" с локатором {AdminDraftPageApplicationSettingsTabLocators.HOST_OBJECT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.HOST_TITLE),
            f'Не нашли заголовок "Хосты" с локатором {AdminDraftPageApplicationSettingsTabLocators.HOST_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.RESULT),
            f'Не нашли раскрывающийся список "Текущий список хостов:" с локатором {AdminDraftPageApplicationSettingsTabLocators.RESULT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SAVE_BUTTON),
            f'Не нашли кнопку "Сохранить" с локатором {AdminDraftPageApplicationSettingsTabLocators.SAVE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.CSP_LINK),
            f'Не нашли ссылку "Content Security Policy" с локатором {AdminDraftPageApplicationSettingsTabLocators.CSP_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.DEVELOPER_INSTRUCTION_LINK),
            f'Не нашли ссылку "Руководство разработчика" с локатором {AdminDraftPageApplicationSettingsTabLocators.DEVELOPER_INSTRUCTION_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.MESSAGE_TEXT_1),
            f'Не нашли текст про CSP с локатором {AdminDraftPageApplicationSettingsTabLocators.MESSAGE_TEXT_1}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.MESSAGE_TEXT_2),
            f'Не нашли текст про обработку запроса с локатором {AdminDraftPageApplicationSettingsTabLocators.MESSAGE_TEXT_2}',
        )


class AppPageMetricsTab(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminMetricsLocators.METRICS_PAGE
        ), f'Не нашли элемент с локатором {AdminMetricsLocators.METRICS_PAGE}'

    @allure.step('Проверка ключевых элементов таба "Метрика"')
    def soft_check_common_elements_on_tab_metrics(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Метрика' черновика игры (#metrics) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.CONTENT),
            f'Не нашли контент на табе метрики с локатором {AdminMetricsLocators.CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.CHARTS_CONTAINER),
            f'Не нашли ни одного графика с локатором {AdminMetricsLocators.CHARTS_CONTAINER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.TOOLTIP),
            f'Не нашли ни одного знака вопроса (подсказка рядом с названием графика) с локатором {AdminMetricsLocators.TOOLTIP}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.PRODUCT_METRICS_TAB),
            f'Не нашли таб "Продуктовые метрики" с локатором {AdminMetricsLocators.PRODUCT_METRICS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.MONETIZATION_METRICS_TAB),
            f'Не нашли таб "Метрики монетизации" с локатором {AdminMetricsLocators.MONETIZATION_METRICS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.TECHNICAL_METRICS_TAB),
            f'Не нашли таб "Технические метрики" с локатором {AdminMetricsLocators.TECHNICAL_METRICS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.SWITCH_ON),
            f'Не нашли тумблер "Показать лидеров по метрикам в категориях" с локатором {AdminMetricsLocators.SWITCH_ON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.SELECTOR),
            f'Не нашли селектор "Все" с локатором {AdminMetricsLocators.SELECTOR}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.LEGEND),
            f'Не нашли значения полосок под графиком с локатором {AdminMetricsLocators.LEGEND}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.HIGHCHARTS_CONTAINER),
            f'Не нашли ни один график с локатором {AdminMetricsLocators.HIGHCHARTS_CONTAINER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.SELECTED_POPUP),
            f'Не нашли ни одного поп-апа с локатором {AdminMetricsLocators.SELECTED_POPUP}',
        )

    @allure.step('Проверка элементов вкладки "Метрики" и их функциональности')
    def check_chartkits_for_metrics_tab(self):
        """Метод проверяет таб "Метрики" - число контейнеров с графиками, работу фильтра, тоггла, загрузку графиков в
        контейнере"""

        expected_value_for_containers_with_charts = 15
        expected_value_for_charts = 15
        with allure.step(
            'Получение списка и сравнение числа контейнеров с графиками во вкладке "Продуктовые метрики" таба "Метрики"'
        ):
            charts_container = self.get_visible_elements(AdminMetricsLocators.CHARTS_CONTAINER)
            num_of_charts_container = len(charts_container)
            assert (
                num_of_charts_container == expected_value_for_containers_with_charts
            ), f'Должно было быть {expected_value_for_containers_with_charts} контейнеров с графиками, получили {num_of_charts_container}'
        with allure.step('Проверка, что фильтр по устройствам работает'):
            self.element_clickable(AdminMetricsLocators.SELECTOR).click()
            self.element_clickable(AdminMetricsLocators.DESKTOP_PLATFORM).click()
            self.get_visible_element(AdminMetricsLocators.CHARTKIT_LOADER)
        with allure.step('Проверка, что тоггл выключается'):
            self.element_clickable(AdminMetricsLocators.SWITCH_ON).click()
            self.get_visible_element(AdminMetricsLocators.SWITCH_OFF, timeout=10.0)
        with allure.step('Проверка, что каждый график внутри контейнеров на странице загружен'):
            self.scroll_to_bottom(timeout=6)
            charts = self.get_present_elements(AdminMetricsLocators.HIGHCHARTS_CONTAINER, timeout=10.0)
            num_of_charts = len(charts)
            assert (
                num_of_charts == expected_value_for_charts
            ), f'Внутри контейнеров должно было быть загружено {expected_value_for_charts} графиков, получили {num_of_charts}'


class AppPagePromotionsTab(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB}'

    @allure.step('Проверка ключевых элементов таба "Промоакции"')
    def soft_check_common_elements_on_tab_promotions(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Промоакции' черновика игры (#metrics) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO),
            f'Не нашли кнопку "Создать промоакцию" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO}',
        )

    @allure.step('Открытие модалки промоакции')
    def create_promotion(self):
        """Метод проверяет открытие модалки промоакции и ввод текста в поле Название"""
        self.get_visible_element(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO)
        self.element_clickable(
            AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO
        ).click()
        title = self.get_visible_element(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_FORM_TITLE)
        input_text = 'Название акции'
        title.send_keys(input_text)

    @allure.step('Изменение время окончания промоакции')
    def change_time(self):
        """Метод меняет время окончания промоакции на следующий день от текущей даты"""
        input_date = self.get_visible_element(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_FORM_TIME)
        self.element_clickable(
            AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_FORM_TIME_BUTTON_DELETE
        ).click()
        new_date = datetime.datetime.now() + datetime.timedelta(days=1)
        new_date_str = new_date.strftime('%d.%m.%Y%H:%M')
        input_date.send_keys(new_date_str)

    @allure.step('Отправка акции на модерацию - успешное заведение')
    def submit_promotion(self):
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_FORM_SUBMIT_BUTTON).click()
        self.get_visible_element(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_FORM_CONFIRM_DIALOG)
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_OK).click()
        self.element_invisible(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_MODAL_WINDOW, timeout=10.0)

    @allure.step('Удаление заведенной акции из таблицы')
    def delete_promotion(self):
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_ROW).click()
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_DELETE).click()
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_OK).click()
        self.element_invisible(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_MODAL_WINDOW)


class AppPagePublishDraft(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPagePublishDraftLocators.OBJECT
        ), f'Не нашли элемент с локатором {AdminDraftPagePublishDraftLocators.OBJECT}'

    @allure.step('Проверка ключевых элементов на странице таба "Опубликовано"')
    def soft_check_elements_on_draft_published_tab(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Опубликовано' в опубликованной игре черновика (#application-info-published).
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LANG_PERCENT),
            f'Не нашли процентаж (процент заполненности) у языка с локатором {AdminDraftPagePublishDraftLocators.LANG_PERCENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LANGUAGE_SELECTOR),
            f'Не нашли кнопку выбора языка с локатором {AdminDraftPagePublishDraftLocators.LANGUAGE_SELECTOR}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.GAME_TRANSLATED),
            f'Не нашли заголовок "Игра переведена на" с локатором {AdminDraftPagePublishDraftLocators.GAME_TRANSLATED}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.GAME_TRANSLATED_VALUE),
            f'Не нашли языки, на которые переведена игра с локатором {AdminDraftPagePublishDraftLocators.GAME_TRANSLATED_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.NAME),
            f'Не нашли заголовок "Название" с локатором {AdminDraftPagePublishDraftLocators.NAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.NAME_VALUE),
            f'Не нашли значение поля "Название" с локатором {AdminDraftPagePublishDraftLocators.NAME_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.SEO),
            f'Не нашли заголовок "Описание для SEO" с локатором {AdminDraftPagePublishDraftLocators.SEO}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.SEO_VALUE),
            f'Не нашли значение поля "Описание для SEO" с локатором {AdminDraftPagePublishDraftLocators.SEO_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.ABOUT_GAME),
            f'Не нашли заголовок "Об игре" с локатором {AdminDraftPagePublishDraftLocators.ABOUT_GAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.ABOUT_GAME_VALUE),
            f'Не нашли значение поля "Об игре" с локатором {AdminDraftPagePublishDraftLocators.ABOUT_GAME_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.HOW_TO_PLAY),
            f'Не нашли заголовок "Как играть" с локатором {AdminDraftPagePublishDraftLocators.HOW_TO_PLAY}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.HOW_TO_PLAY_VALUE),
            f'Не нашли значения поля "Как играть" с локатором {AdminDraftPagePublishDraftLocators.HOW_TO_PLAY_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.VERSION),
            f'Не нашли заголовок "Версия" с локатором {AdminDraftPagePublishDraftLocators.VERSION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.VERSION_VALUE),
            f'Не нашли значение поля "Версия" с локатором {AdminDraftPagePublishDraftLocators.VERSION_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME),
            f'Не нашли заголовок "Ссылка на игру" с локатором {AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME_OPEN_BUTTON),
            f'Не нашли кнопку "Открыть" в блоке "Ссылка на игру" с локатором {AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME_OPEN_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME_DOWNLOAD_ARCHIVE_BUTTON),
            f'Не нашли кнопку "Скачать архив" с локатором {AdminDraftPagePublishDraftLocators.LINK_TO_THE_GAME_DOWNLOAD_ARCHIVE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.CATEGORY),
            f'Не нашли заголовок "Категории" с локатором {AdminDraftPagePublishDraftLocators.CATEGORY}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.CATEGORY_VALUE),
            f'Не нашли значение поля "Категории" с локатором {AdminDraftPagePublishDraftLocators.CATEGORY_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.TAGS),
            f'Не нашли заголовок "Теги" с локатором {AdminDraftPagePublishDraftLocators.TAGS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.TAGS_VALUE),
            f'Не нашли значение поля "Теги" с локатором {AdminDraftPagePublishDraftLocators.TAGS_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.KEYWORDS),
            f'Не нашли заголовок "Ключевые слова.." с локатором {AdminDraftPagePublishDraftLocators.KEYWORDS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.KEYWORDS_VALUE),
            f'Не нашли значение поля "Ключевые слова.." с локатором {AdminDraftPagePublishDraftLocators.KEYWORDS_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.ICON),
            f'Не нашли заголовок "Иконка" с локатором {AdminDraftPagePublishDraftLocators.ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_ICON),
            f'Не нашли опубликованную иконку с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.COVER),
            f'Не нашли заголовок "Обложка" с локатором {AdminDraftPagePublishDraftLocators.COVER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_COVER),
            f'Не нашли опубликованную обложку с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_COVER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.VIDEO_GAMEPLAY_TITLE),
            f'Не нашли заголовок "Видео геймплея" с локатором {AdminDraftPagePublishDraftLocators.VIDEO_GAMEPLAY_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.VERTICAL_VIDEO_TITLE),
            f'Не нашли подзаголовок "Вертикальное видео" с локатором {AdminDraftPagePublishDraftLocators.VERTICAL_VIDEO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.VERTICAL_VIDEO_VALUE),
            f'Не нашли вертикальное видео с локатором {AdminDraftPagePublishDraftLocators.VERTICAL_VIDEO_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.HORIZONTAL_VIDEO_TITLE),
            f'Не нашли заголовок "Горизонтальное видео" с локатором {AdminDraftPagePublishDraftLocators.HORIZONTAL_VIDEO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.HORIZONTAL_VIDEO_VALUE),
            f'Не нашли горизонтальное видео с локатором {AdminDraftPagePublishDraftLocators.HORIZONTAL_VIDEO_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.GIF_TITLE),
            f'Не нашли заголовок "GIF-изображение" с локатором {AdminDraftPagePublishDraftLocators.GIF_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.GIF_VALUE),
            f'Не нашли загруженное gif-изображение с локатором {AdminDraftPagePublishDraftLocators.GIF_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.SCREENSHOTS_TITLE),
            f'Не нашли заголовок "Скриншоты" с локатором {AdminDraftPagePublishDraftLocators.SCREENSHOTS_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.SCREENSHOTS_VALUE),
            f'Не нашли блок с загруженными скриншотами с локатором {AdminDraftPagePublishDraftLocators.SCREENSHOTS_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.MOBILE_TAB),
            f'Не нашли таб "Мобильные" в блоке "Скриншоты" с локатором {AdminDraftPagePublishDraftLocators.MOBILE_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.DESKTOP_TAB),
            f'Не нашли таб "Десктопные" в блоке "Скриншоты" с локатором {AdminDraftPagePublishDraftLocators.DESKTOP_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.GENERAL_TITLE),
            f'Не нашли заголовок "Общее" с локатором {AdminDraftPagePublishDraftLocators.GENERAL_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PLATFORM),
            f'Не нашли подзаголовок "Поддерживаемые платформы" с локатором {AdminDraftPagePublishDraftLocators.PLATFORM}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PLATFORM_VALUE),
            f'Не нашли значение поля "Поддерживаемые платформы" с локатором {AdminDraftPagePublishDraftLocators.PLATFORM_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.ORIENTATION),
            f'Не нашли заголовок "Ориентация" с локатором {AdminDraftPagePublishDraftLocators.ORIENTATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.ORIENTATION_VALUE),
            f'Не нашли значение поля "Ориентация" с локатором {AdminDraftPagePublishDraftLocators.ORIENTATION_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.AGE),
            f'Не нашли заголовок "Возрастной рейтинг" с локатором {AdminDraftPagePublishDraftLocators.AGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.AGE_VALUE),
            f'Не нашли значение поля "Возрастной рейтинг" с локатором {AdminDraftPagePublishDraftLocators.AGE_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.AUTHORIZATION_OBJECT),
            f'Не нашли заголовок "Игра поддерживает авторизацию или лидерборд" с локатором {AdminDraftPagePublishDraftLocators.AUTHORIZATION_OBJECT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.AUTHORIZATION_VALUE),
            f'Не нашли значение поля "Игра поддерживает авторизацию.." с локатором {AdminDraftPagePublishDraftLocators.AUTHORIZATION_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.CLOUD),
            f'Не нашли заголовок "Игра использует облачные сохранения" с локатором {AdminDraftPagePublishDraftLocators.CLOUD}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.LAST_MODIFICATION),
            f'Не нашли заголовок "Последнее изменение" с локатором {AdminDraftPagePublishDraftLocators.LAST_MODIFICATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.FIRST_MODIFICATION),
            f'Не нашли заголовок "Дата первой публикации" с локатором {AdminDraftPagePublishDraftLocators.FIRST_MODIFICATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.BUTTON_DELETE),
            f'Не нашли кнопку "Удалить" с локатором {AdminDraftPagePublishDraftLocators.BUTTON_DELETE}',
        )

    @allure.step('Переключение на языковой таб "Русский" в черновике')
    def select_russian_language(self):
        self.scroll_to_visible_web_element(AdminDraftPagePublishDraftLocators.LANGUAGE_PANEL)
        language_panel_to_choose_ru = self.get_visible_element(AdminDraftPagePublishDraftLocators.LANGUAGE_RUS_BUTTON)
        self.click_through(language_panel_to_choose_ru)

    def get_game_translated_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.GAME_TRANSLATED_VALUE).text

    def get_name_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.NAME_VALUE).text

    def get_seo_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.SEO_VALUE).text

    def get_about_game_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.ABOUT_GAME_VALUE).text

    def get_how_to_play_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.HOW_TO_PLAY_VALUE).text

    def get_version_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.VERSION_VALUE).text

    def get_category_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.CATEGORY_VALUE).text

    def get_tags_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.TAGS_VALUE).text

    def get_keywords_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.KEYWORDS_VALUE).text

    def get_age_value_text(self):
        return self.get_visible_element(AdminDraftPagePublishDraftLocators.AGE_VALUE).text


class AppPageApplicationPanelTab(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationPanelLocators.PAGE
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationPanelLocators.PAGE}'

    @allure.step('Проверка ключевых элементов таба "Панель управления"')
    def soft_check_common_elements_on_tab_application_panel(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Панель управления' черновика игры (##application-panel) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.STATUS),
            f'Не нашли статус игры с локатором {AdminDraftPageApplicationPanelLocators.STATUS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_ALERTS),
            f'Не нашли предупреждение с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_ALERTS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.WIDGET_PLAY_TIME),
            f'Не нашли виджет "Время играния на игрока" с локатором {AdminDraftPageApplicationPanelLocators.WIDGET_PLAY_TIME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.WIDGET_PLAYERS),
            f'Не нашли виджет "Игроки" с локатором {AdminDraftPageApplicationPanelLocators.WIDGET_PLAYERS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.WIDGET_PLAY_TIME_PER_PLAYER),
            f'Не нашли виджет "Время играния на игрока" с локатором {AdminDraftPageApplicationPanelLocators.WIDGET_PLAY_TIME_PER_PLAYER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.WIDGET_GAME_READY_API),
            f'Не нашли виджет "Game Ready, сек" с локатором {AdminDraftPageApplicationPanelLocators.WIDGET_GAME_READY_API}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.WIDGET_GAME_READY_API_CONTENT),
            f'Не нашли текст (Начните вызывать API..) в виджете "Game Ready, сек" с локатором {AdminDraftPageApplicationPanelLocators.WIDGET_GAME_READY_API_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationPanelLocators.PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_COUNTRY
            ),
            f'Не нашли виджет "Распределение игроков по странам" с локатором {AdminDraftPageApplicationPanelLocators.PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_COUNTRY}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationPanelLocators.PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_PLATFORMS
            ),
            f'Не нашли виджет "Распределение игроков по платформам" с локатором {AdminDraftPageApplicationPanelLocators.PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_PLATFORMS}',
        )


class AppPageTabMetricsInap(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_PAGE
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_PAGE}'
        self.element_invisible(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_THROBBER, timeout=20.0)
        self.wait_for_complete_page_load()

    @allure.step('Проверка ключевых элементов таба "Метрики покупок" в табе "Метрики"')
    def soft_check_common_elements_on_draft_purchases_tab_metrics_inap(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Метрики покупок' в 1212! (#inapps) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_METRICS_TAB),
            f'Не нашли таб "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_METRICS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_REPORT_TAB),
            f'Не нашли таб "Отчет" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_REPORT_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TRANSACTIONS_TAB),
            f'Не нашли таб "Транзакции" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TRANSACTIONS_TAB}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_CONTENT),
            f'Не нашли контент в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_WIDGETS),
            f'Не нашли панель виджетов в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_WIDGETS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_CHARTS),
            f'Не нашли панель графиков в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_CHARTS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_HINT),
            f'Не нашли ни одного хинта (подсказка знак вопроса на любой виджете) в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE),
            f'Не нашли контролы даты в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_SELECT),
            f'Не нашли селекторы в табе "Метрики" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_SELECT}',
        )

    @allure.step('Проверка ключевых элементов табе "Отчет"')
    def soft_check_common_elements_on_draft_purchases_tab_metrics_inap_report(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE),
            f'Не нашли контролы даты в табе "Отчет" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TABLE),
            f'Не нашли таблицу в табе "Отчет" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TABLE}',
        )

    @allure.step('Проверка ключевых элементов табе "Транзакции"')
    def soft_check_common_elements_on_draft_purchases_tab_metrics_inap_transactions(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE),
            f'Не нашли контролы даты в табе "Транзакции" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_DATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_SELECT),
            f'Не нашли селекторы в табе "Транзакции" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_SELECT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_INPUT),
            f'Не нашли поле для ввода текста в табе "Транзакции" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TABLE),
            f'Не нашли таблицу в табе "Транзакции" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TABLE}',
        )


class AppPageTabAds(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageApplicationAdsTabLocators.ADS_TAB_MAIL_ELEMENT, 10
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_MAIL_ELEMENT}'
        self.wait_for_complete_page_load()

    @allure.step('Проверка ключевых элементов таба "Реклама"')
    def soft_check_common_elements_on_ads_tab(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов таба 'Реклама' в черновике (#ads) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_BLOCK),
            f'Не нашли заголовок "Статистика РСЯ" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_BLOCK}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNERS_TITLE_HEADER
            ),
            f'Не нашли заголовок "Sticky баннеры" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNERS_TITLE_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_BLOCK),
            f'Не нашли заголовок '
            f'"Пройдите экспресс-курс по монетизации ваших игр" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_BLOCK}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_BUTTON),
            f'Не нашли кнопку "Посмотреть курс" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_SECTION),
            f'Не нашли описание блока '
            f'"Пройдите экспресс-курс по монетизации ваших игр" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_VIDEO_COURSE_SECTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_PORTRAIT_ORIENTATION_TITLE
            ),
            f'Не нашли пункт '
            f'"Sticky-баннеры в портретной ориентации" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_PORTRAIT_ORIENTATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_BANNER_IN_PORTRAIT_ORIENTATION_BUTTON
            ),
            f'Не нашли кнопку отображения рекламы в пункте '
            f'"Sticky-баннеры в портретной ориентации" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_BANNER_IN_PORTRAIT_ORIENTATION_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_LANDSCAPE_ORIENTATION_TITLE
            ),
            f'Не нашли пункт '
            f'"Sticky-баннеры в альбомной ориентации" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_LANDSCAPE_ORIENTATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS__IN_DESKTOP_ORIENTATION_TITLE
            ),
            f'Не нашли пункт "Sticky-баннеры на десктопе" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS__IN_DESKTOP_ORIENTATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_DESKTOP_ORIENTATION_CHECKBOX
            ),
            f'Не нашли чек-бокс в пункте '
            f'"Sticky-баннеры на десктопе" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_IN_DESKTOP_ORIENTATION_CHECKBOX}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_TITLE
            ),
            f'Не нашли пункт '
            f'"Использовать API для показа sticky-баннера" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_CHECKBOX
            ),
            f'Не нашли чек-бокс в пункте'
            f'"Использовать API для показа sticky-баннера" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_CHECKBOX}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_TEXT),
            f'Не нашли текст описания блока "Sticky-баннера" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_STICKY_TEXT}',
        )

    @allure.step('Проверка блока "Статистика РСЯ"')
    def check_block_rsy_statistics(self):
        pull_or_prestable_config = 'pull' in self.driver.current_url or 'prestable' in self.driver.current_url
        expected_locator = (
            AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_BUTTON
            if pull_or_prestable_config
            else AdminDraftPageApplicationAdsTabLocators.ADS_TAB_SETTINGS_RSYA_LINKS
        )
        self.get_visible_element(expected_locator, timeout=10)


class PagePromoCampaignCommon(BasePage):
    """'BaseObject для классов EditingNewPromoCampaign и EditingCreatedPromoCampaign'"""

    @allure.step('Запуск промокампании и проверка, что промокампания в статусе "Активна"')
    def wait_for_checked_status_campaign(self, max_wait_time):
        time.sleep(10)
        retry_count = (max_wait_time - 10) // 10
        for attempt in range(retry_count):
            try:
                self.get_visible_element(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_STATUS_ACTIVE)
                break
            except TimeoutException:
                if attempt < retry_count - 1:
                    time.sleep(10)
                else:
                    pytest.fail(f'Не дождались нужного статуса после более чем {max_wait_time} секунд ожидания.')


class EditingNewPromoCampaign(PagePromoCampaignCommon):
    """Элементы на странице редактирования новой рекламной компании в админке"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPagePromoCampaignLocators.CONTENT
        ), f'Не нашли элемент с локатором {AdminDraftPagePromoCampaignLocators.CONTENT}'

    @allure.step('Проверка ключевых элементов страницы редактирования новой рекламной компании')
    def soft_check_common_elements_on_editing_new_promo_compaign_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на странице редактирования новой рекламной компании в админке софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN),
            f'Не нашли блок с рекламной компанией с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.INPUT),
            f'Не нашли инпут недельного бюджета с локатором {AdminDraftPagePromoCampaignLocators.INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.INPUT_TITLE),
            f'Не нашли заголовок "Недельный бюджет" с локатором {AdminDraftPagePromoCampaignLocators.INPUT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.CREATE_BUTTON),
            f'Не нашли кнопку "Создать" с локатором {AdminDraftPagePromoCampaignLocators.CREATE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.LEGAL_MESSAGE),
            f'Не нашли текст "Создавая рекламную компанию.." с локатором {AdminDraftPagePromoCampaignLocators.LEGAL_MESSAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.CHARTS_TAB),
            f'Не нашли таб "Метрики" на странице создания промокампании с локатором {AdminDraftPagePromoCampaignLocators.CHARTS_TAB}',
        )


class EditingCreatedPromoCampaign(PagePromoCampaignCommon):
    """Элементы на странице редактрования созданной ранее рекламной компании в админке"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN
        ), f'Не нашли элемент с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN}'

    @allure.step('Проверка ключевых элементов страницы редактирования существующей рекламной компании')
    def soft_check_common_elements_on_editing_created_promo_compaign_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на странице редактирования созданной ранее рекламной компании в админке софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.LEGAL_MESSAGE),
            f'Не нашли ссылку в тексте "Создавая рекламную компанию.." с локатором {AdminDraftPagePromoCampaignLocators.LEGAL_MESSAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.CANCEL_BUTTON),
            f'Не нашли кнопку "Отмена" с локатором {AdminDraftPagePromoCampaignLocators.CANCEL_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DELETE_PROMO_BUTTON),
            f'Не нашли кнопку "Удалить" с локатором {AdminDraftPagePromoCampaignLocators.DELETE_PROMO_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_BALANCE),
            f'Не нашли значение баланса с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_BALANCE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_REFRESH_BALANCE),
            f'Не нашли кнопку "Обновить" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_REFRESH_BALANCE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_TOP_UP_BALANCE),
            f'Не нашли кнопку "Пополнить" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_TOP_UP_BALANCE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.TEXT_WITH_RECOMMENDATION),
            f'Не нашли подсказку про рекомендуемый недельный бюджет с локатором {AdminDraftPagePromoCampaignLocators.TEXT_WITH_RECOMMENDATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.PLATFORMS_ANDROID),
            f'Не нашли переключатель "Android" с локатором {AdminDraftPagePromoCampaignLocators.PLATFORMS_ANDROID}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.PLATFORMS_IOS),
            f'Не нашли переключатель "IOS" с локатором {AdminDraftPagePromoCampaignLocators.PLATFORMS_IOS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.PLATFORMS_DESKTOP),
            f'Не нашли переключатель "Desktop" с локатором {AdminDraftPagePromoCampaignLocators.PLATFORMS_DESKTOP}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.PLATFORMS),
            f'Не нашли блок "Платформы" с локатором {AdminDraftPagePromoCampaignLocators.PLATFORMS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.INPUT),
            f'Не нашли инпут недельного бюджета с локатором {AdminDraftPagePromoCampaignLocators.INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.INPUT_TITLE),
            f'Не нашли заголовок "Недельный бюджет" с локатором {AdminDraftPagePromoCampaignLocators.INPUT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.SAVE_BUTTON),
            f'Не нашли кнопку "Сохранить" с локатором {AdminDraftPagePromoCampaignLocators.SAVE_BUTTON}',
        )

    @allure.step('Проверка графика и фильтров с устройствами в табе "Метрики" на странице промокампании')
    def check_charts(self):
        with allure.step('Кликаем в таб "Метрики" на страницу редактирования промокампании'):
            find_create_button = self.driver.find_elements(*AdminDraftPagePromoCampaignLocators.CREATE_BUTTON)
            if find_create_button:
                self.scroll_to_bottom(timeout=3)
            chaty_tab = self.get_visible_element(AdminDraftPagePromoCampaignLocators.CHARTS_TAB)
            self.scroll_to_web_element(chaty_tab, align_to_top=True)
            self.click_through(chaty_tab)
            with allure.step('Проверка отображения графика и фильтра с устройствами'):
                self.wait_for_complete_page_load()
                self.get_visible_element(AdminDraftPagePromoCampaignLocators.CHART_PLAYERS, timeout=20.0)
                self.get_visible_element(AdminDraftPagePromoCampaignLocators.CHART_FILTERS, timeout=10.0)


class AppPageABTestIcons(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.element_invisible(AdminDraftPageABExperimentLaunch.THROBBER, timeout=15.0)
        self.wait_for_complete_page_load()

    @allure.step('Проверка ключевых элементов таба "A/B-тест иконок"')
    def soft_check_elements_on_ab_tests_home_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на лендинг-странице A/B эксперементирования.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_CONTENT, timeout=10.0),
            f'Не нашли контентную часть таба AB-тестирования с локатором {AdminDraftPageABExperimentLaunch.ABT_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_BUTTON),
            f'Не нашли кнопку перехода к заявке с локатором {AdminDraftPageABExperimentLaunch.ABT_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_WIDGETS),
            f'Не нашли виджет варианта эксперементирования с локатором {AdminDraftPageABExperimentLaunch.ABT_WIDGETS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_DESCRIPTION),
            f'Не нашли блок с описанием AB-тестирования с локатором {AdminDraftPageABExperimentLaunch.ABT_DESCRIPTION}',
        )

    @allure.step('Проверка соответствия количества виджетов на лендинг странице A/B тестирования')
    def check_widgets_count(self):
        """Проверка, что на лендинг-странице AB-тестирования отображается 3 виджета"""
        expected_count = 3
        widgets = self.get_present_elements(AdminDraftPageABExperimentLaunch.ABT_WIDGETS)
        assert (
            len(widgets) == expected_count
        ), f'Ожидали, что на странице {expected_count} виджета, полученный результат {len(widgets)}'


class AppPageFrame(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDraftPageFrameLocators.FRAME
        ), f'Не нашли элемент с локатором {AdminDraftPageFrameLocators.FRAME}'

    @allure.step('Удалить опубликованный флаг из таблицы')
    def remove_flag(self):
        """Метод для удаления опубликованного флага из таблицы"""

        with allure.step('Рефреш страницы и переключение на фрейм Varioqub'):
            self.driver.refresh()
            self.get_visible_element(AdminDraftPageFrameLocators.FRAME)
            self.switch_to_frame(AdminDraftPageFrameLocators.FRAME)
        with allure.step('Клик на кнопку дропдауна созданного флага'):
            self.get_visible_element(AdminFlagsTabLocators.DROPDOWN_BUTTON).click()
        with allure.step('Клик на кнопку удаления флага в раскрывшемся списке'):
            self.element_clickable(AdminFlagsTabLocators.REMOVE_FLAG, timeout=15.0).click()
        with allure.step('Клик на кнопку удаления в открывшемся диалоге'):
            self.element_clickable(AdminFlagsTabLocators.REMOVE_BUTTON, timeout=10.0).click()
        with allure.step('Публикация конфига с удаленными значениями'):
            self.element_clickable(AdminFlagsTabLocators.CONFIG_PUBLISH_BUTTON, timeout=10.0).click()
            self.element_clickable(AdminFlagsTabLocators.PUBLISH_BUTTON, timeout=10.0).click()
        with allure.step('Проверяем, что флаг удален из таблицы'):
            self.element_invisible(AdminFlagsTabLocators.RESULT, timeout=10.0)

    @allure.step('Создание проекта конфигурации флагов (если не создан)')
    def create_project_for_flags_and_experiments(self):
        """Метод создает проект конфигурации флагов если он еще не создан. Актуально для табов 'Флаги' и 'Эксперименты'"""

        find_continue_button = self.driver.find_elements(*AdminFlagsTabLocators.CONTINUE_BUTTON)
        if find_continue_button:
            self.click_through(find_continue_button[0])
            self.element_invisible(AdminFlagsTabLocators.THROBBER, timeout=15.0)


class EditingABExperimentsPage(BasePage):
    """Элементы для редактирования A/B экспериментов в админке"""

    def __init__(self, driver):
        super().__init__(driver)
        self.button_icon_attach_control = self.get_present_element(
            AdminDraftPageABExperimentLaunch.ICON_BUTTON_ATTACH_CONTROL, timeout=20.0
        )
        self.button_cover_attach_control = self.get_present_element(
            AdminDraftPageABExperimentLaunch.COVER_BUTTON_ATTACH_CONTROL, timeout=20.0
        )
        self.button_send_to_moderation = self.element_clickable(
            AdminDraftPageABExperimentLaunch.SEND_TO_MODERATION_BUTTON, timeout=15.0
        )

    @allure.step('Проверка ключевых элементов на странице редактирования A/B заявки на эксперимент')
    def soft_check_elements_on_ab_tests_editing_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на странице редактирования заявки на A/B эксперимент в админке.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ICON_BUTTON_ATTACH_CONTROL),
            f'Не нашли контрол загрузки иконки с локатором {AdminDraftPageABExperimentLaunch.ICON_BUTTON_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.BACK_BUTTON),
            f'Не нашли кнопку "Назад" с локатором {AdminDraftPageABExperimentLaunch.BACK_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.COVER_BUTTON_ATTACH_CONTROL),
            f'Не нашли контрол загрузки обложки с локатором {AdminDraftPageABExperimentLaunch.COVER_BUTTON_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.SEND_TO_MODERATION_BUTTON),
            f'Не нашли кнопку "Отправить на модерацию" с локатором {AdminDraftPageABExperimentLaunch.SEND_TO_MODERATION_BUTTON}',
        ),
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.SWITCH_ON),
            f'Не нашли активный тоггл "Применить иконку и обложку для остальных черновиков" с локатором {AdminDraftPageABExperimentLaunch.SWITCH_ON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.STATUS_TITLE_CREATE),
            f'Не нашли статус "Создание" с локатором {AdminDraftPageABExperimentLaunch.STATUS_TITLE_CREATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.STATUS_TITLE_MODERATION),
            f'Не нашли статус "Модерация" с локатором {AdminDraftPageABExperimentLaunch.STATUS_TITLE_MODERATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.STATUS_TITLE_LAUNCHED),
            f'Не нашли статус "Запущен" с локатором {AdminDraftPageABExperimentLaunch.STATUS_TITLE_LAUNCHED}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.STATUS_TITLE_STOPPED),
            f'Не нашли статус "Остановлен" с локатором {AdminDraftPageABExperimentLaunch.STATUS_TITLE_STOPPED}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.RUSSIAN_DRAFT_TITLE),
            f'Не нашли тайтл "Русский" с локатором {AdminDraftPageABExperimentLaunch.RUSSIAN_DRAFT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ENGLISH_DRAFT_TITLE),
            f'Не нашли тайтл "Английский" с локатором  {AdminDraftPageABExperimentLaunch.ENGLISH_DRAFT_TITLE}',
        )


class AppPageExperimentCreationPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminExperimentsTabLocators.PANEL
        ), f'Не нашли элемент с локатором {AdminExperimentsTabLocators.PANEL}'

    @allure.step('Проверка элементов создания экспериментов')
    def soft_check_common_elements_on_tab_experiments(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов создания эксперимента софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.TITLE),
            f'Не нашли заголовок "Новый эксперимент" с локатором {AdminExperimentsTabLocators.TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.INPUT_TITLE),
            f'Не нашли инпут поля "Название" с локатором {AdminExperimentsTabLocators.INPUT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.INPUT_VALUE),
            f'Не нашли инпут "Value" с локатором {AdminExperimentsTabLocators.INPUT_VALUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.INPUT_KEY),
            f'Не нашли инпут "Key" с локатором {AdminExperimentsTabLocators.INPUT_KEY}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.RIGHT_PANEL),
            f'Не нашли блок "Проверка эксперимента" с локатором {AdminExperimentsTabLocators.RIGHT_PANEL}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.SAVE_BUTTON),
            f'Не нашли кнопку "Сохранить и запустить" с локатором {AdminExperimentsTabLocators.SAVE_BUTTON}',
        )

    @allure.step('Получаем элемент заголовка')
    def get_input_title_element(self):
        return self.get_visible_element(AdminExperimentsTabLocators.INPUT_TITLE)

    @allure.step('Проверка элемент инпута "KEY"')
    def get_input_key_element(self):
        return self.get_visible_element(AdminExperimentsTabLocators.INPUT_KEY)

    @allure.step('Проверка элемент инпута "VALUE"')
    def get_input_value_element(self):
        return self.get_visible_element(AdminExperimentsTabLocators.INPUT_VALUE)

    @allure.step('Кликаем на кнопку "Сохранить"')
    def click_save_button(self):
        self.element_clickable(AdminExperimentsTabLocators.SAVE_BUTTON).click()


class AppPageBuildsExp(BasePage):
    @allure.step('Проверка ключевых элементов таба "A/B-тесты версий"')
    def soft_check_elements_on_builds_tests_main_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на лендинг-странице A/B экспериментирования билдов.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.MAIN_PAGE_CONTENT),
            f'Не нашли контентную часть таба AB-тесты версий с локатором {AdminDraftPageBuildExpLaunch.MAIN_PAGE_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_BUTTON),
            f'Не нашли кнопку перехода к заявке с локатором {AdminDraftPageABExperimentLaunch.ABT_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.MAIN_PAGE_LANDING),
            f'Не нашли блок лендинга с локатором {AdminDraftPageBuildExpLaunch.MAIN_PAGE_LANDING}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.ABT_DESCRIPTION),
            f'Не нашли блок с описанием AB-тестов версий с локатором {AdminDraftPageABExperimentLaunch.ABT_DESCRIPTION}',
        )


class AppPageEditingBuildExperiments(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.select_file_button = self.get_present_element(
            AdminDraftPageBuildExpLaunch.SELECT_FILE_BUTTON, timeout=10.0
        )

    @allure.step('Проверка ключевых элементов на странице редактирования A/B заявки на эксперимент')
    def soft_check_elements_on_build_exp_editing_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов на странице редактирования заявки с билдом для AB-тестов версий в админке.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.SELECT_FILE_BUTTON),
            f'Не нашли контрол загрузки файла с локатором {AdminDraftPageBuildExpLaunch.SELECT_FILE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.SUBMIT_REQUEST_BUTTON),
            f'Не нашли кнопку "Отправить заявку" с локатором {AdminDraftPageBuildExpLaunch.SUBMIT_REQUEST_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.ALERT),
            f'Не нашли алерт "Подготовка обновленной версии" с локатором {AdminDraftPageBuildExpLaunch.ALERT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.EXPERIMENT_NAME),
            f'Не нашли поле "Название эксперимента" с локатором {AdminDraftPageBuildExpLaunch.EXPERIMENT_NAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.EXPERIMENT_DESCRIPTION),
            f'Не нашли поле "Что изменилось" с локатором {AdminDraftPageBuildExpLaunch.EXPERIMENT_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.PREPARE_STATE),
            f'Не нашли статус "Подготовка" с локатором {AdminDraftPageBuildExpLaunch.PREPARE_STATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.MODERATION_STATE),
            f'Не нашли статус "Модерация" с локатором {AdminDraftPageBuildExpLaunch.MODERATION_STATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.LAUNCH_STATE),
            f'Не нашли статус "Запуск" с локатором {AdminDraftPageBuildExpLaunch.LAUNCH_STATE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageBuildExpLaunch.RESULTS_STATE),
            f'Не нашли статус "Итоги" с локатором {AdminDraftPageBuildExpLaunch.RESULTS_STATE}',
        )

    @allure.step('Заполнение полей "Название эксперимента" и "Что изменилось" в заявке')
    def send_text_to_fields(self):
        with allure.step('Отправка тестового текста с допустимым количеством символов в каждое поле из списка'):
            blocks = [
                self.get_visible_element(AdminDraftPageBuildExpLaunch.EXPERIMENT_DESCRIPTION),
                self.get_visible_element(AdminDraftPageBuildExpLaunch.EXPERIMENT_NAME),
            ]
        for block in blocks:
            block.send_keys('Тестовая заявка автотестами')

    @allure.step('Подготовка заявки и отправка в обработку')
    def submit_build_ab_experiment_request(self):
        """Метод для подготовки заявки к обработке"""

        with allure.step('Загрузка архива'):
            select_file_button = self.get_present_element(AdminDraftPageBuildExpLaunch.SELECT_FILE_INPUT)
            path_to_archive = './data/admin_draft_files/archive.zip'
            upload_file(select_file_button, path_to_archive)
        with allure.step('Проверка отображения уведомления об успехе загрузки'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.SUCCESS_NOTIFICATION)
        with allure.step('Проверка отображения текста "Файл загружен"'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.SUCCESS_MESSAGE)
        with allure.step('Клик на кнопку "Отправить заявку"'):
            self.find_element_and_click(AdminDraftPageBuildExpLaunch.SUBMIT_REQUEST_BUTTON)
        with allure.step('Проверка отображения уведомления о получении заявки'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.APPLICATION_ALERT, timeout=8.0)
        with allure.step('Проверка отображения кнопки "Удалить заявку"'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.DELETE_REQUEST_BUTTON)

    @allure.step('Проверка, что версия обработана и можно отправлять заявку на модерацию')
    @retry(TimeoutException, tries=4, delay=10, logger=None)
    def wait_for_checked_status_for_ab_builds(self):
        self.driver.refresh()
        self.get_visible_element(AdminDraftPageBuildExpLaunch.SUCCESS_ALERT, timeout=10.0)
        with allure.step('Проверка наличия ссылки в поле "Предпросмотр версии"'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.PREVIEW_LINK)

    @allure.step('Отправка обработанной заявки на модерацию')
    def submit_request_for_ab_builds(self):
        """Метод для отправки обработанной заявки на модерацию"""

        with allure.step('Клик на кнопку "Отправить заявку"'):
            self.find_element_and_click(AdminDraftPageBuildExpLaunch.SUBMIT_REQUEST_TO_MODERATION_BUTTON)
        with allure.step('Проверка отображения уведомления о получении заявки'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.MODERATION_ALERT)
        with allure.step('Проверяем, что статус заявки "Модерация"'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.MODERATION_STATE)

    @allure.step('Отмена и удаление заявки')
    def cancel_and_delete_request_for_ab_builds(self):
        """Метод для проверки отмены и удаления заявки"""

        with allure.step('Отзываем заявку'):
            self.find_element_and_click(AdminDraftPageBuildExpLaunch.CANCEL_REQUEST_BUTTON)
        with allure.step('Удаляем заявку'):
            self.find_element_and_click(AdminDraftPageBuildExpLaunch.DELETE_REQUEST_BUTTON, timeout=10.0)
        with allure.step('Проверяем, что осталась старая версия и заявка удалена"'):
            self.get_visible_element(AdminDraftPageBuildExpLaunch.OLD_VERSION_ALERT, timeout=10.0)
            self.element_invisible(AdminDraftPageBuildExpLaunch.DELETE_REQUEST_BUTTON)
