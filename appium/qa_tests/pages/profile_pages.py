import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.services_config_data import XSOLLA_AUTH_SERVICES
from pages.currency.balance_popup_page import BalancePopupElement
from utilities.common.utils import insert_data_into_locator
from locators.external_elements_locators import ExternalElementsLocators
from locators.profile_page_locators import PlayhopProfilePageLocators, GamesProfilePageLocators, ProfilePageLocators
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CommonCataloguePage
from data.profile import (
    LEGAL_INFO_TITLE_TEXT,
    LEGAL_PERMISSION_PERSONAL_DATA_TEXT,
    LEGAL_PERMISSION_PURCHASES_TEXT,
    LEGAL_LINK_TEXT,
    LEGAL_LINK_URL,
)


class ProfilePage:
    """Factory for ProfilePage"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            XsollaProfilePage(driver, *args, **kwargs)
            if driver.games_service in XSOLLA_AUTH_SERVICES
            else PassportProfilePage(driver, *args, **kwargs)
        )


class RecoveryCodeProfile:
    """Data to add to locators"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopRecoveryCodeProfile(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesRecoveryCodeNewProfile(driver, *args, **kwargs)
        )


class CommonProfilePage(BasePage):

    @allure.step('Нажатие кнопки "Изменить" в блоке "Мои игры"')
    def click_edit_button_on_your_games_block(self):
        self.element_clickable(GamesProfilePageLocators.MY_GAMES_EDIT_BTN).click()

    @allure.step('Нажатие кнопки удаления игры с ожидаемым id {game_id} в блоке "Мои игры"')
    def click_delete_game_btn_on_expected_game(self, game_id):
        game_locator = insert_data_into_locator(GamesProfilePageLocators.NEEDED_GAME_CARD_PARENT, game_id)
        game_card = self.get_present_element(game_locator)
        self.get_visible_element(
            GamesProfilePageLocators.PROFILE_RECENT_GAMES_DELETE_BUTTON, parent_element=game_card
        ).click()
        self.element_invisible(game_locator)

    @allure.step('Проверка наличия игры {game_id} в блоке "Мои игры"')
    def is_game_present_on_your_game_block(self, game_id):
        return self.is_element_visible(
            insert_data_into_locator(GamesProfilePageLocators.NEEDED_GAME_CARD, game_id), timeout=15
        )

    @allure.step('Проверка наличия крестиков на играх в блоке "Мои игры"')
    def check_delete_button_visible_on_games_card_block(self):
        soft = SoftAsserts()
        games_card = self.get_visible_elements(GamesProfilePageLocators.GAME_CARD)
        for card in games_card:
            soft.assert_true(
                self.is_element_visible(
                    GamesProfilePageLocators.PROFILE_RECENT_GAMES_DELETE_BUTTON, parent_element=card
                ),
                'У игры не отображается крестик!',
            )
        soft.assert_all()

    @allure.step('Получение числа включенных тумблеров в блоке юридической информации')
    def get_count_on_tumblers_legal_info(self):
        return len(self.get_visible_elements(GamesProfilePageLocators.LEGAL_INFO_ON_TUMBLERS, 10))

    @allure.step('Получение числа включенных тумблеров уведомлений')
    def get_count_of_on_subscriptions_tumblers(self):
        if self.driver.is_mobile:
            with allure.step('Раскрываем блоки настроек и юр. информации для тачей'):
                legal = self.get_visible_element(locator=ProfilePageLocators.LEGAL_INFO_WIDGET)
                settings = self.get_visible_element(locator=ProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET)
                self.scroll_to_click(legal)
                self.scroll_to_click(settings)
        return len(self.get_visible_elements(PlayhopProfilePageLocators.USER_SUBSCRIPTIONS_ON_TUMBLERS, 10))

    @allure.step('Скролл к блоку "Юридическая информация"')
    def scroll_to_legal_block(self):
        self.scroll_to_web_element(self.get_present_element(ProfilePageLocators.LEGAL_INFO_WIDGET))

    @allure.step('Открытие блока юридической информации на мобилках')
    def expand_mobile_legal_block(self):
        if self.driver.is_mobile:
            self.element_clickable(ProfilePageLocators.LEGAL_INFO_WIDGET).click()

    @allure.step('Проверка видимости элементов блока юридической информации')
    def soft_check_legal_block(self, soft_assert: SoftAsserts, is_login: bool):
        with allure.step('Проверка, что пермишены видны'):
            page_elements = [
                (ProfilePageLocators.LEGAL_INFO_TITLE, 'Не нашли заголовок блока с локатором {}'),
                (
                    ProfilePageLocators.LEGAL_INFO_LINK,
                    'Не нашли подблок со ссылкой на лицензионное соглашение с локатором {}',
                ),
                (
                    ProfilePageLocators.LEGAL_INFO_PURCHASES,
                    'Не нашли согласие делиться данными о покупках с локатором {}',
                ),
            ]
            if is_login:
                page_elements += [
                    (
                        ProfilePageLocators.LEGAL_INFO_PERSONAL_DATA,
                        'Не нашли согласие на использование личных данных с локатором {}',
                    ),
                ]

            self.expand_mobile_legal_block()
            for locator, message in page_elements:
                self.soft_check_element_visible(soft_assert, locator, message.format(locator))
        with allure.step('Проверка, что ссылка лицензионного соглашения в href не пустая'):
            legal_link = self.get_visible_element(ProfilePageLocators.LICENSE_AGREEMENT_LINK)
            href_value = legal_link.get_attribute('href')
            soft_assert.assert_true(
                href_value != '', 'Ожидали, что у ссылки лицензионного соглашения не пустой url в href'
            )

    @allure.step('Проверка текста элементов блока юридической информации')
    def soft_check_legal_block_text(self, lang, is_login: bool, soft_assert: SoftAsserts):
        checks_text = [
            (
                LEGAL_INFO_TITLE_TEXT[lang],
                self.get_visible_element(ProfilePageLocators.LEGAL_INFO_TITLE).text,
            ),
            (
                LEGAL_LINK_TEXT[lang],
                self.get_visible_element(ProfilePageLocators.LEGAL_INFO_LINK).text,
            ),
            (
                LEGAL_PERMISSION_PURCHASES_TEXT[self.driver.games_service][lang],
                self.get_visible_element(ProfilePageLocators.LEGAL_INFO_PURCHASES).text,
            ),
        ]
        if is_login:
            checks_text += [
                (
                    LEGAL_PERMISSION_PERSONAL_DATA_TEXT[self.driver.games_service][lang],
                    self.get_visible_element(ProfilePageLocators.LEGAL_INFO_PERSONAL_DATA).text,
                ),
            ]

        for expected, actual in checks_text:
            soft_assert.assert_equal(actual, expected, f'Ожидали текст "{expected}", но получили: "{actual}"')

    @allure.step('Нажатие на кнопку "Лицензионное соглашение"')
    def click_legal_link(self):
        self.find_element_and_click(ProfilePageLocators.LICENSE_AGREEMENT_LINK)

    @allure.step('Проверка перехода по ссылке лицензионного соглашения')
    def check_legal_link_click(self):
        expected_url_path = LEGAL_LINK_URL[self.driver.games_service]
        self.click_legal_link()
        self.switch_to_window(-1)
        self.wait_string_in_url(expected_url_path)

    @allure.step('Открытие попапа баланса')
    def open_balance_popup(self):
        self.element_clickable(ExternalElementsLocators.PORTAL_CURRENCY).click()
        return BalancePopupElement(self.driver)

    @allure.step('Проверка ключевых элементов страницы профиля')
    def soft_check_common_elements_on_profile_page(self, soft_assert: SoftAsserts):
        """Метод для проверки страницы Профиля софт-ассертами."""

        page_elements = [
            (GamesProfilePageLocators.USER_PICTURE, 'Не нашли аватарку пользователя с локатором {}'),
            (
                GamesProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_TITLE,
                'Не нашли заголовок блока "Настройки уведомлений" с локатором {}',
            ),
            (GamesProfilePageLocators.RECOVERY_CODE, 'Не нашли блок с кодом восстановления с локатором {}'),
            (GamesProfilePageLocators.ADV_DISABLE, 'Не нашли блок с отключением рекламы с локатором {}'),
            (GamesProfilePageLocators.SHORTCUT_BLOCK, 'Не нашли блок с выносом ярлыка с локатором {}'),
            (GamesProfilePageLocators.SHORTCUT_BLOCK_TITLE, 'Не нашли заголовок блока с выносом ярлыка с локатором {}'),
            (
                GamesProfilePageLocators.SHORTCUT_BLOCK_DESCRIPTION,
                'Не нашли описание блока с выносом ярлыка с локатором {}',
            ),
            (
                GamesProfilePageLocators.PROFILE_RECENT_GAMES_WIDGET_TITLE,
                'Не нашли заголовок блока "Мои игры" с локатором {}',
            ),
        ]

        page_elements_desktop = [
            (
                GamesProfilePageLocators.USER_SUBSCRIPTIONS_TUMBLERS_BLOCK,
                'Не нашли содержимое блока "Настройки уведомлений" с локатором {}',
            ),
            (GamesProfilePageLocators.ADV_DISABLE_BUTTON, 'Не нашли кнопку "Отключить рекламу" с локатором {}'),
            (
                GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION,
                'Не нашли описание блока "Отключение рекламы" с локатором {}',
            ),
        ]

        if not self.driver.is_mobile:
            page_elements += page_elements_desktop

        for locator, message in page_elements:
            self.soft_check_element_visible(soft_assert, locator, message.format(locator))

    def expand_setting_for_mobile(self):
        if self.driver.is_mobile:
            with allure.step('Раскрываем блок настроек в профиле'):
                is_opened_state = self.is_element_present(
                    ProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_SETTINGS_OPENED, timeout=1
                )
                if not is_opened_state:
                    self.click_through(
                        self.get_visible_element(ProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_SETTINGS)
                    )

    @allure.step('Получение состояния настроек первого тумблера блока "Настройка уведомлений"')
    def get_tumbler_state(self):
        checked_class = 'tumbler-module__checked'

        settings = self.get_present_element(locator=ProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET)
        self.scroll_to_web_element(element=settings, align_to_top=False)
        self.expand_setting_for_mobile()
        tumbler = self.get_visible_element(ProfilePageLocators.USER_SUBSCRIPTIONS_TUMBLER)
        tumbler_state = True if checked_class in tumbler.get_attribute('class') else False
        return tumbler_state

    @allure.step('Изменение состояния настроек тумблера на противоположное')
    def change_tumbler_state(self):
        self.find_element_and_click(ProfilePageLocators.USER_SUBSCRIPTIONS_TUMBLER)
        time.sleep(1)  # небольшое ожидание, чтобы значения тумблеров установились

    @allure.step('Разворачивание блока отключения рекламы на мобилках')
    def expand_ad_disable_block_mobile(self):
        if self.driver.is_mobile:
            self.find_element_and_click(ProfilePageLocators.ADV_DISABLE_BLOCK_MOBILE)


class GamesRecoveryCodeNewProfile(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            GamesProfilePageLocators.RECOVERY_CODE, 10
        ), f'Не нашли элемент с локатором {GamesProfilePageLocators.RECOVERY_CODE}'
        # Виджет рекавери кода становится интерактивным (действия на клик) только после загрузки js скриптов,
        # ожидания вида element_clickable не помогут, поэтому добавлено ожидание для стабильности
        self.wait_for_complete_page_load()

    @allure.step('Получение элемента с кодом восстановления покупок')
    def get_recovery_code_element(self):
        if self.driver.is_mobile:
            self.open_mobile_recovery_code_block()
        return self.element_clickable(GamesProfilePageLocators.RECOVERY_CODE_CODE)

    @allure.step('Получение элемента message box')
    def get_message_box_element(self):
        return self.get_visible_element(GamesProfilePageLocators.MESSAGE_BOX)

    @allure.step('Получение текста в message box')
    def get_message_box_message_text(self):
        time.sleep(2)  # для избежания флаки появления текста
        return self.get_visible_element(
            GamesProfilePageLocators.MESSAGE_BOX_CONTENT, parent_element=self.get_message_box_element()
        ).text

    @allure.step('Получение элемента описания кода восстановления')
    def get_recovery_code_hint_element(self):
        return self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE_HINT)

    @allure.step('Получение элемента авторизации в блоке с кодом восстановления')
    def get_recovery_code_hint_link_login(self):
        return self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN)

    @allure.step('Открытие блока с кодом восстановления')
    def open_mobile_recovery_code_block(self):
        self.element_clickable(GamesProfilePageLocators.PROFILE_WIDGET_ARROW_DOWN).click()

    @allure.step('Получение ссылки в кнопке логина в блоке кода восстановления')
    def get_link_on_login_element(self):
        self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE_HINT)
        return self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN)

    @allure.step('Получение поля ввода с кодом восстановления')
    def get_recovery_code_input_element(self):
        if self.driver.is_mobile:
            self.open_mobile_recovery_code_block()
        recovery_code = self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE)
        return self.get_present_element(GamesProfilePageLocators.RECOVERY_CODE_INPUT, parent_element=recovery_code)

    @allure.step('Получение кнопки "Отправить" в блоке с кодом восстановления')
    def get_recovery_code_send_btn_element(self):
        return self.get_visible_element(GamesProfilePageLocators.RECOVERY_CODE_INPUT_BUTTON)

    @staticmethod
    @allure.step('Проверка наличия текста {expected} в MessageBox')
    def check_message_box_text_is_correct(expected, actual):
        assert actual == expected, f'Ожидали увидеть сообщение в MessageBox "{expected}", а получили "{actual}"'


class PlayhopRecoveryCodeProfile(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PlayhopProfilePageLocators.RECOVERY_CODE, 10
        ), f'Не нашли элемент с локатором {PlayhopProfilePageLocators.RECOVERY_CODE}'
        # Виджет рекавери кода становится интерактивным (действия на клик) только после загрузки js скриптов,
        # ожидания вида element_clickable не помогут, поэтому добавлено ожидание для стабильности
        self.wait_for_complete_page_load()

    @allure.step('Получение элемента с кодом восстановления покупок')
    def get_recovery_code_element(self):
        if self.driver.is_mobile:
            self.open_mobile_recovery_code_block()
        return self.element_clickable(PlayhopProfilePageLocators.RECOVERY_CODE_CODE)

    @allure.step('Получение элемента message box')
    def get_message_box_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.MESSAGE_BOX)

    @allure.step('Получение текста в message box')
    def get_message_box_message_text(self):
        time.sleep(2)  # для избежания флаки появления текста
        return self.get_visible_element(
            PlayhopProfilePageLocators.MESSAGE_BOX_CONTENT, parent_element=self.get_message_box_element()
        ).text

    @allure.step('Получение элемента описания кода восстановления')
    def get_recovery_code_hint_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE_HINT)

    @allure.step('Получение элемента авторизации в блоке с кодом восстановления')
    def get_recovery_code_hint_link_login(self):
        return self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN)

    @allure.step('Открытие блока с кодом восстановления')
    def open_mobile_recovery_code_block(self):
        self.element_clickable(PlayhopProfilePageLocators.PROFILE_WIDGET_ARROW_DOWN).click()

    @allure.step('Получение ссылки в кнопке логина в блоке кода восстановления')
    def get_link_on_login_element(self):
        self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE_HINT)
        return self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN)

    @allure.step('Получение поля ввода с кодом восстановления')
    def get_recovery_code_input_element(self):
        if self.driver.is_mobile:
            self.open_mobile_recovery_code_block()
        recovery_code = self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE)
        return self.get_present_element(PlayhopProfilePageLocators.RECOVERY_CODE_INPUT, parent_element=recovery_code)

    @allure.step('Получение кнопки "Отправить" в блоке с кодом восстановления')
    def get_recovery_code_send_btn_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.RECOVERY_CODE_INPUT_BUTTON)

    @staticmethod
    @allure.step('Проверка наличия текста {expected} в MessageBox')
    def check_message_box_text_is_correct(expected, actual):
        assert actual == expected, f'Ожидали увидеть сообщение в MessageBox "{expected}", а получили "{actual}"'


class XsollaProfilePage(CommonCataloguePage, CommonProfilePage):
    """Class to Profile Page"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PlayhopProfilePageLocators.PROFILE_PAGE_MAIN_BLOCK, 10
        ), f'Не нашли элемент с локатором {PlayhopProfilePageLocators.PROFILE_PAGE_MAIN_BLOCK}'

    @allure.step('Проверка элементов страницы Профиля под залогином')
    def soft_check_authorized_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы профиля под залогином софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.driver.refresh()  # stabilization for xsolla auth (for auth cookie)
        self.soft_check_common_elements_on_profile_page(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_PICTURE),
            f'Не нашли аватарку пользователя с локатором {PlayhopProfilePageLocators.USER_PICTURE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_INFO),
            f'Не нашли блок с именем и аватаркой пользователя с локатором {PlayhopProfilePageLocators.USER_INFO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.MY_GAMES_EDIT_BTN),
            f'Не нашли кнопку "Изменить" в блоке "Мои игры" с локатором {PlayhopProfilePageLocators.MY_GAMES_EDIT_BTN}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(PlayhopProfilePageLocators.RECOVERY_CODE_INPUT, 10),
                f'Не нашли инпут кода восстановления с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_INPUT}',
            )
            soft_assert.assert_true(
                self.is_element_present(PlayhopProfilePageLocators.RECOVERY_CODE_HINT),
                f'Не нашли описание блока "Код восстановления" с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_HINT}',
            )

    @allure.step('Проверка элементов страницы Профиля под не залогином')
    def soft_check_not_authorized_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы профиля под незалогином софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_common_elements_on_profile_page(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_LOGIN),
            f'Не нашли блок "Войдите, чтобы получать.." с локатором {PlayhopProfilePageLocators.USER_LOGIN}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_LOGIN_LINK),
            f'Не нашли кнопку "Войдите" рядом с аватаркой с локатором {PlayhopProfilePageLocators.USER_LOGIN_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN),
            f'Не нашли дефолтную аватарку с локатором {PlayhopProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.GO_TO_GAMES_LINK),
            f'Не нашли ссылку поиграть в блоке "Мои игры" с локатором {PlayhopProfilePageLocators.GO_TO_GAMES_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET),
            f'Не нашли блок "Настройка уведомлений" с локатором {PlayhopProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.LEGAL_INFO_WIDGET),
            f'Не нашли блок "Юридическая информация" с локатором {PlayhopProfilePageLocators.LEGAL_INFO_WIDGET}',
        )
        if self.driver.is_mobile:
            soft_assert.assert_false(
                self.is_element_visible(PlayhopProfilePageLocators.RECOVERY_CODE_HINT, 1),
                f'Описание блока "Код восстановления" с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_HINT} отображается, хотя не должно',
            )
            soft_assert.assert_false(
                self.is_element_visible(PlayhopProfilePageLocators.ADV_DISABLE_BUTTON, 1),
                f'Кнопка отключения рекламы с локатором {PlayhopProfilePageLocators.ADV_DISABLE_BUTTON} отображается, хотя не должна',
            )
            soft_assert.assert_false(
                self.is_element_visible(PlayhopProfilePageLocators.USER_SUBSCRIPTIONS_ON_TUMBLERS, 1),
                f' Тумблеры отключения уведомлений с локатором {PlayhopProfilePageLocators.USER_SUBSCRIPTIONS_ON_TUMBLERS} отображаются, хотя не должны',
            )
            soft_assert.assert_false(
                self.is_element_visible(PlayhopProfilePageLocators.LEGAL_INFO_ON_TUMBLERS, 1),
                f' Тумблер блока юридической информации с локатором {PlayhopProfilePageLocators.LEGAL_INFO_ON_TUMBLERS} отображается, хотя не должен',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(PlayhopProfilePageLocators.RECOVERY_CODE_CODE),
                f'Не нашли код восстановления с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_CODE}',
            )
            soft_assert.assert_true(
                self.is_element_present(PlayhopProfilePageLocators.RECOVERY_CODE_HINT),
                f'Не нашли описание блока "Код восстановления" с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_HINT}',
            )
            soft_assert.assert_true(
                self.is_element_present(PlayhopProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN),
                f'Не нашли кнопку "Войти" в блоке "Код восстановления" с локатором {PlayhopProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN}',
            )

    @allure.step('Проверка элементов блока уже отключенной рекламы')
    def soft_check_already_disabled_adv(self, soft_assert: SoftAsserts):
        """Метод, для проверки включенного блока отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.ADV_DISABLE_BANNER),
            f'Не нашли счетчик отключенной рекламы с локатором {PlayhopProfilePageLocators.ADV_DISABLE_BANNER}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.ADV_DISABLE_DESCRIPTION),
            f'Не нашли описание блока отключенной рекламы с локатором {PlayhopProfilePageLocators.ADV_DISABLE_DESCRIPTION}',
        )

    @allure.step('Проверка элементов блока отключения рекламы')
    def soft_check_disabled_adv_block(self, soft_assert: SoftAsserts):
        """Метод, для проверки блока отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.ADV_DISABLE_BUTTON),
            f'Не нашли кнопку отключить рекламу с локатором {PlayhopProfilePageLocators.ADV_DISABLE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopProfilePageLocators.ADV_DISABLE_DESCRIPTION),
            f'Не нашли описание блока отключенной рекламы с локатором {PlayhopProfilePageLocators.ADV_DISABLE_DESCRIPTION}',
        )

    @allure.step('Получение текста сообщения об отключенной рекламе')
    def get_adv_already_disables_counter_text(self):
        return self.get_visible_element(PlayhopProfilePageLocators.ADV_DISABLE_BANNER).text

    @allure.step('Получение текста блока отключения рекламы')
    def get_disable_ads_block_description_text(self):
        return self.get_visible_element(PlayhopProfilePageLocators.ADV_DISABLE_DESCRIPTION).text

    @allure.step('Получение элемента кнопки входа')
    def get_login_button_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_LOGIN_LINK)

    @allure.step('Получение элемента блока информации о пользователе')
    def get_user_info_block_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_INFO)

    @allure.step('Получение иконки неавторизованного пользователя')
    def get_user_icon_without_login_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN)

    @allure.step('Получение блока авторизации пользователя')
    def get_user_login_block(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_LOGIN)

    @allure.step('Получение аватарки пользователя')
    def get_user_picture_element(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_PICTURE)

    @allure.step('Проверка кликабельности блока выноса ярлыка')
    def check_shortcut_block_clickable(self):
        self.element_clickable(PlayhopProfilePageLocators.SHORTCUT_BLOCK)

    @allure.step('Получение отображаемого имени пользователя')
    def get_autorized_user_displayed_name(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_DISPLAYED_NAME).text

    @allure.step('Получение отображаемого email пользователя')
    def get_autorized_user_displayed_email(self):
        return self.get_visible_element(PlayhopProfilePageLocators.USER_DISPLAYED_EMAIL).text

    @allure.step('Получение числа игр в блоке "Мои игры"')
    def get_games_count_on_my_games_block(self):
        return len(self.get_visible_elements(PlayhopProfilePageLocators.GAME_CARD))

    @allure.step('Открытие окна редактирования профиля по иконке камеры')
    def click_camera_icon_btn_on_user_picture_and_check_user_edit_opened(self):
        self.element_clickable(PlayhopProfilePageLocators.USER_CAMERA_ON_PICTURES).click()
        self.switch_to_window(-1)
        assert self.is_element_present(
            PlayhopProfilePageLocators.USER_XSOLLA_PROFILE
        ), 'Не открылось окно редактирования профиля XSOLLA'

    @allure.step('Открытие окна редактирования профиля по кнопке "Изменить"')
    def click_change_btn_on_user_info_block_and_check_user_edit_opened(self):
        self.element_clickable(PlayhopProfilePageLocators.USER_INFO_LINK).click()
        self.switch_to_window(-1)
        assert self.is_element_present(
            PlayhopProfilePageLocators.USER_XSOLLA_PROFILE
        ), 'Не открылось окно редактирования профиля'

    @allure.step('Открытие окна редактирования профиля нажатием по аватарке')
    def click_on_user_picture_btn_and_check_user_edit_opened(self):
        self.element_clickable(PlayhopProfilePageLocators.USER_PICTURE).click()
        self.switch_to_window(-1)
        assert self.is_element_present(
            PlayhopProfilePageLocators.USER_XSOLLA_PROFILE
        ), 'Не открылось окно редактирования профиля'

    @allure.step('Нажатие на кнопку отключения рекламы')
    def click_disable_adv_button(self):
        self.element_clickable(PlayhopProfilePageLocators.ADV_DISABLE_BUTTON).click()

    @allure.step('Проверка отсутствия игр в блоке "Мои игры"')
    def check_no_games_in_the_my_games_section(self):
        self.element_invisible(PlayhopProfilePageLocators.GAME_CARD)

    @allure.step('Проверка отображения пустого раздела "Мои игры"')
    def check_empty_section_my_games_is_visible(self):
        self.get_visible_element(PlayhopProfilePageLocators.PROFILE_RECENT_GAMES_EMPTY_SECTION)

    @allure.step('Проверка, что в описании блока слово "поиграть" является ссылкой')
    def get_my_games_hint_link_to_play(self):
        return self.get_visible_element(PlayhopProfilePageLocators.GO_TO_GAMES_LINK)

    @allure.step('Проверка непустого блока "Мои игры"')
    def check_recent_games_block_is_not_empty(self):
        with allure.step('Проверка, что в блоке "Ваши игры" на странице профиля не пустой список игр'):
            list_of_recent_games = self.get_visible_elements(PlayhopProfilePageLocators.PROFILE_RECENT_GAMES_LIST)
            assert list_of_recent_games, 'Список игр пуст!'
        with allure.step('Проверка заголовка блока "Ваши игры"'):
            recent_games_block_title = self.get_visible_element(
                PlayhopProfilePageLocators.PROFILE_RECENT_GAMES_WIDGET_TITLE
            )
            assert (
                recent_games_block_title.text != ''
            ), f'не найден заголовок "Ваши игры" {recent_games_block_title.text}'
        with allure.step('Проверка, что у всех игр в блоке "Ваши игры" не пустой тайтл'):
            your_games_list = self.get_visible_elements(PlayhopProfilePageLocators.PROFILE_RECENT_GAME_TITLE)
            found_values = [game.text for game in your_games_list]
            assert your_games_list, 'Список элементов пуст. Проверить, что у карточек игр в блоке Ваши игры есть тайтл'
            assert '' not in found_values, 'Ожидали, что у всех карточек игр в блоке "Ваши игры" не пустой тайтл'
        with allure.step('Проверка, что у всех игр в блоке "Ваши игры" не пустой url в href'):
            your_games_url = self.get_visible_elements(PlayhopProfilePageLocators.GAME_URL)
            found_values = [game.get_attribute('href') for game in your_games_url]
            assert your_games_url, 'Список элементов пуст. Проверить, что у игр в блоке Ваши игры не пустой url в href'
            assert '' not in found_values, 'Ожидали, что у всех карточек игр в блоке "Ваши игры" есть url в href'


class PassportProfilePage(CommonCataloguePage, CommonProfilePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            GamesProfilePageLocators.PROFILE_PAGE_MAIN_BLOCK, 10
        ), f'Не нашли элемент с локатором {GamesProfilePageLocators.PROFILE_PAGE_MAIN_BLOCK}'

    @allure.step('Проверка элементов блока уже отключенной рекламы')
    def soft_check_already_disabled_adv(self, soft_assert: SoftAsserts):
        """Метод, для проверки включенного блока отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.ADV_DISABLE_BANNER),
            f'Не нашли счетчик отключенной рекламы с локатором {GamesProfilePageLocators.ADV_DISABLE_BANNER}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION),
            f'Не нашли описание блока отключенной рекламы с локатором {GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION}',
        )

    @allure.step('Проверка элементов блока отключения рекламы')
    def soft_check_disabled_adv_block(self, soft_assert: SoftAsserts):
        """Метод, для проверки блока отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.ADV_DISABLE_BUTTON),
            f'Не нашли кнопку отключить рекламу с локатором {GamesProfilePageLocators.ADV_DISABLE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION),
            f'Не нашли описание блока отключенной рекламы с локатором {GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION}',
        )

    @allure.step('Проверка элементов страницы Профиля под залогином')
    def soft_check_authorized_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы профиля под залогином софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.driver.refresh()  # stabilization for xsolla auth (for auth cookie)
        self.soft_check_common_elements_on_profile_page(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_PICTURE),
            f'Не нашли аватарку пользователя с локатором {GamesProfilePageLocators.USER_PICTURE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_INFO),
            f'Не нашли блок с именем и аватаркой пользователя с локатором {GamesProfilePageLocators.USER_INFO}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.MY_GAMES_EDIT_BTN),
            f'Не нашли кнопку "Изменить" в блоке "Мои игры" с локатором {GamesProfilePageLocators.MY_GAMES_EDIT_BTN}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(GamesProfilePageLocators.RECOVERY_CODE_INPUT, 10),
                f'Не нашли инпут кода восстановления с локатором {GamesProfilePageLocators.RECOVERY_CODE_INPUT}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamesProfilePageLocators.RECOVERY_CODE_HINT),
                f'Не нашли описание блока "Код восстановления" с локатором {GamesProfilePageLocators.RECOVERY_CODE_HINT}',
            )

    @allure.step('Проверка элементов страницы Профиля под не залогином')
    def soft_check_not_authorized_profile_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы профиля под незалогином софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_common_elements_on_profile_page(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_LOGIN),
            f'Не нашли блок "Войдите, чтобы получать.." с локатором {GamesProfilePageLocators.USER_LOGIN}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_LOGIN_LINK),
            f'Не нашли кнопку "Войдите" рядом с аватаркой с локатором {GamesProfilePageLocators.USER_LOGIN_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN),
            f'Не нашли дефолтную аватарку с локатором {GamesProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.GO_TO_GAMES_LINK),
            f'Не нашли ссылку поиграть в блоке "Мои игры" с локатором {GamesProfilePageLocators.GO_TO_GAMES_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET),
            f'Не нашли блок "Настройка уведомлений" с локатором {GamesProfilePageLocators.USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamesProfilePageLocators.LEGAL_INFO_WIDGET),
            f'Не нашли блок "Юридическая информация" с локатором {GamesProfilePageLocators.LEGAL_INFO_WIDGET}',
        )
        if self.driver.is_mobile:
            soft_assert.assert_false(
                self.is_element_visible(GamesProfilePageLocators.RECOVERY_CODE_HINT, 1),
                f'Описание блока "Код восстановления" с локатором {GamesProfilePageLocators.RECOVERY_CODE_HINT} отображается, хотя не должно',
            )
            soft_assert.assert_false(
                self.is_element_visible(GamesProfilePageLocators.ADV_DISABLE_BUTTON, 1),
                f'Кнопка отключения рекламы с локатором {GamesProfilePageLocators.ADV_DISABLE_BUTTON} отображается, хотя не должна',
            )
            soft_assert.assert_false(
                self.is_element_visible(GamesProfilePageLocators.USER_SUBSCRIPTIONS_ON_TUMBLERS, 1),
                f' Тумблеры отключения уведомлений с локатором {GamesProfilePageLocators.USER_SUBSCRIPTIONS_ON_TUMBLERS} отображаются, хотя не должны',
            )
            soft_assert.assert_false(
                self.is_element_visible(GamesProfilePageLocators.LEGAL_INFO_ON_TUMBLERS, 1),
                f' Тумблер блока юридической информации с локатором {GamesProfilePageLocators.LEGAL_INFO_ON_TUMBLERS} отображается, хотя не должен',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(GamesProfilePageLocators.RECOVERY_CODE_CODE),
                f'Не нашли код восстановления с локатором {GamesProfilePageLocators.RECOVERY_CODE_CODE}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamesProfilePageLocators.RECOVERY_CODE_HINT),
                f'Не нашли описание блока "Код восстановления" с локатором {GamesProfilePageLocators.RECOVERY_CODE_HINT}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamesProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN),
                f'Не нашли кнопку "Войти" в блоке "Код восстановления" с локатором {GamesProfilePageLocators.RECOVERY_CODE_HINT_LINK_LOGIN}',
            )

    @allure.step('Получение текста сообщения об отключенной рекламе')
    def get_adv_already_disables_counter_text(self):
        return self.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BANNER).text

    @allure.step('Получение элемента кнопки входа')
    def get_login_button_element(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_LOGIN_LINK)

    @allure.step('Получение иконки неавторизованного пользователя')
    def get_user_icon_without_login_element(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_PICTURE_WITHOUT_LOGIN)

    @allure.step('Получение блока авторизации пользователя')
    def get_user_login_block(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_LOGIN)

    @allure.step('Получение аватарки пользователя')
    def get_user_picture_element(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_PICTURE)

    @allure.step('Получение элемента блока информации о пользователе')
    def get_user_info_block_element(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_INFO)

    @allure.step('Проверка кликабельности блока выноса ярлыка')
    def check_shortcut_block_clickable(self):
        self.element_clickable(GamesProfilePageLocators.SHORTCUT_BLOCK)

    @allure.step('Получение отображаемого имени пользователя')
    def get_autorized_user_displayed_name(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_DISPLAYED_NAME).text

    @allure.step('Получение отображаемого email пользователя')
    def get_autorized_user_displayed_email(self):
        return self.get_visible_element(GamesProfilePageLocators.USER_DISPLAYED_EMAIL).text

    @allure.step('Получение числа игр в блоке "Мои игры"')
    def get_games_count_on_my_games_block(self):
        return len(self.get_visible_elements(GamesProfilePageLocators.GAME_CARD))

    @allure.step('Нажатие на кнопку отключения рекламы')
    def click_disable_adv_button(self):
        self.element_clickable(GamesProfilePageLocators.ADV_DISABLE_BUTTON).click()

    @allure.step('Получение текста блока отключения рекламы')
    def get_disable_ads_block_description_text(self):
        return self.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_DESCRIPTION).text

    @allure.step('Открытие окна редактирования профиля по иконке камеры')
    def click_camera_icon_btn_on_user_picture_and_check_user_edit_opened(self):
        self.element_clickable(GamesProfilePageLocators.USER_CAMERA_ON_PICTURES).click()
        assert self.is_element_present(
            GamesProfilePageLocators.USER_POPUP_PROFILE
        ), 'Не открылось окно редактирования профиля'

    @allure.step('Открытие окна редактирования профиля по кнопке "Изменить"')
    def click_change_btn_on_user_info_block_and_check_user_edit_opened(self):
        self.element_clickable(GamesProfilePageLocators.USER_INFO_LINK).click()
        assert self.is_element_present(
            GamesProfilePageLocators.USER_POPUP_PROFILE
        ), 'Не открылось окно редактирования профиля'

    @allure.step('Открытие окна редактирования профиля нажатием по аватарке')
    def click_on_user_picture_btn_and_check_user_edit_opened(self):
        self.element_clickable(GamesProfilePageLocators.USER_PICTURE).click()
        self.switch_to_window(-1)
        assert self.is_element_present(
            GamesProfilePageLocators.USER_POPUP_PROFILE
        ), 'Не открылось окно редактирования профиля'

    @allure.step('Проверка отсутствия игр в блоке "Мои игры"')
    def check_no_games_in_the_my_games_section(self):
        self.element_invisible(GamesProfilePageLocators.GAME_CARD)

    @allure.step('Проверка отображения пустого раздела "Мои игры"')
    def check_empty_section_my_games_is_visible(self):
        self.get_visible_element(GamesProfilePageLocators.PROFILE_RECENT_GAMES_EMPTY_SECTION)

    @allure.step('Проверка, что в описании блока слово "поиграть" является ссылкой')
    def get_my_games_hint_link_to_play(self):
        return self.get_visible_element(GamesProfilePageLocators.GO_TO_GAMES_LINK)

    @allure.step('Проверка непустого блока "Мои игры"')
    def check_recent_games_block_is_not_empty(self):
        with allure.step('Проверка, что в блоке "Ваши игры" на странице профиля не пустой список игр'):
            list_of_recent_games = self.get_visible_elements(GamesProfilePageLocators.PROFILE_RECENT_GAMES_LIST)
            assert list_of_recent_games, 'Список игр пуст!'
        with allure.step('Проверка заголовка блока "Ваши игры"'):
            recent_games_block_title = self.get_visible_element(
                GamesProfilePageLocators.PROFILE_RECENT_GAMES_WIDGET_TITLE
            )
            assert (
                recent_games_block_title.text != ''
            ), f'не найден заголовок "Ваши игры" {recent_games_block_title.text}'
        with allure.step('Проверка, что у всех игр в блоке "Ваши игры" не пустой тайтл'):
            your_games_list = self.get_visible_elements(GamesProfilePageLocators.PROFILE_RECENT_GAMES_WIDGET_TITLE)
            found_values = [game.text for game in your_games_list]
            assert your_games_list, 'Список элементов пуст. Проверить, что у карточек игр в блоке Ваши игры есть тайтл'
            assert '' not in found_values, 'Ожидали, что у всех карточек игр в блоке "Ваши игры" не пустой тайтл'
        with allure.step('Проверка, что у всех игр в блоке "Ваши игры" не пустой url в href'):
            your_games_url = self.get_visible_elements(GamesProfilePageLocators.GAME_URL)
            assert your_games_url, 'Список элементов пуст. Проверить, что у игр в блоке Ваши игры не пустой url в href'
            found_values = [game.get_attribute('href') for game in your_games_url]
            assert '' not in found_values, 'Ожидали, что у всех карточек игр в блоке "Ваши игры" есть url в href'
