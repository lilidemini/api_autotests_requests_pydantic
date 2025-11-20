import os
import random
import re
import time
import unicodedata
from unicodedata import normalize

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from retry import retry
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchWindowException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    MoveTargetOutOfBoundsException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from utilities.common.local_storage import set_force_lang_cookie, remove_force_lang_cookie
from data.catalogue_data import (
    ADV_ATTRIBUTE,
    NEW_ADV_ATTRIBUTE,
    FEED_BLOCK_SUGGESTED,
    FEED_BLOCK_HITS,
    FEED_BLOCK_PARTNER_EVENTS,
)
from data.categories_tags import (
    PROMOS_CATEGORY_NAME,
    GAME_CATEGORIES,
    AMOUNT_OF_CARDS_IN_FEED_CATEGORY,
    AMOUNT_OF_CARDS_IN_FEED_CATEGORY_MOBILE,
    RECOMMENDED_CATEGORY_NAME,
    RECOMMENDED_CATEGORY_NAME_MOBILE,
    LEFT_MENU_CATEGORIES_HEADER_TEXT,
    CATEGORIES_NOT_FOR_RANDOM_OPENING,
)
from data.games import CHANGE_BUTTON_TEXTS, DONE_BUTTON_TEXTS
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, KUBR_LANG
from data.manifest import MANIFEST_DATA
from data.page_elements import LOGIN_LINK_TEXT, SEARCH_INPUT_PLACEHOLDER_TEXT
from data.seo_data import SEO_MAIN_PAGE_TITLE
from data.services_config_data import ServiceNames, DISTRIB_SERVICES, MAIN_SERVICES
from locators.adv_locators import GridAdvLocators, CatalogueAdvLocators
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import (
    CataloguePageLocators,
    PlayhopCataloguePageLocators,
    CategoryHubPageLocators,
)
from locators.external_elements_locators import ExternalElementsLocators
from locators.footer_locators import FooterLocators
from locators.game_page_locators import GamePageLocators
from locators.left_menu_page_locators import LeftMenuPageLocators, PlayhopLeftMenuPageLocators
from locators.main_page_locators import (
    MainPageLocators,
    PlayhopMainPageLocators,
)
from locators.partners_events_locators import PartnerFeedBlockLocators
from locators.passport_locators import PassportMenuLocators, PassportPagesLocators, PlayhopPassportMenuLocators
from locators.profile_page_locators import ProfilePageLocators
from locators.promo_locators import PromosPageLocators
from locators.promocodes_locators import PromocodesLocators
from locators.search_results_page_locators import SearchResultsPageLocators
from pages.app_pages import AppPage
from pages.base_pages import BasePage
from pages.currency.balance_popup_page import BalancePopupElement
from pages.game_pages import GamePage
from pages.game_pages import GamePlayPopup
from pages.passport_popup_pages import PassportPopup
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.catalogue.utils import (
    check_game_link_can_open_by_web_element,
    get_expected_amount_of_game_card_in_suggested_block,
)
from utilities.catalogue.utils import get_catalogue_adv_locator
from utilities.common.string_methods import assert_text_pairs, clear_url_from_params
from utilities.common.utils import error_with_attach, is_kubr_domain
from utilities.common.utils import get_navbar_elements, insert_data_into_locator, get_elem_for_pages
from utilities.game.utils import wait_game_added_to_my_games
from utilities.login.login_user import login_user_full
from utilities.seo.seo_helpers import collect_title_alt_pairs


class CataloguePage:
    """Factory for CataloguePage"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopCataloguePage(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesCataloguePage(driver, *args, **kwargs)
        )


class CommonCataloguePage(BasePage):
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    @allure.step('Проверка элементов шапки')
    def soft_check_header_elements(self, soft_assert: SoftAsserts, distrib_page=False):
        """Метод, для проверки хедера софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.HEADER, 5),
            f'Не нашли шапку с локатором {CataloguePageLocators.HEADER}',
        )
        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(CataloguePageLocators.SEARCH_ICON),
                f'Не нашли иконку лупы в шапке с локатором {CataloguePageLocators.SEARCH_ICON}',
            )
        else:
            if self.driver.is_int_service:
                soft_assert.assert_true(
                    self.is_element_present(PlayhopMainPageLocators.HEADER_GENERAL_LOGO),
                    f'Не нашли лого в шапке с локатором {PlayhopMainPageLocators.HEADER_GENERAL_LOGO}',
                )
                soft_assert.assert_true(
                    self.is_element_present(PlayhopMainPageLocators.HEADER_LOGO_PART_YANDEX),
                    f'Не нашли иконки плейхопа в шапке с локатором {PlayhopMainPageLocators.HEADER_LOGO_PART_YANDEX}',
                )
                soft_assert.assert_true(
                    self.is_element_present(PlayhopCataloguePageLocators.SEARCH_INPUT),
                    f'Не нашли строку поиска в шапке с локатором {PlayhopCataloguePageLocators.SEARCH_INPUT}',
                )
            else:
                soft_assert.assert_true(
                    self.is_element_present(MainPageLocators.HEADER_GENERAL_LOGO),
                    f'Не нашли лого в шапке с локатором {MainPageLocators.HEADER_GENERAL_LOGO}',
                )
                if distrib_page:
                    soft_assert.assert_true(
                        self.is_element_present(MainPageLocators.HEADER_DISTRIB_SINGLE_LOGO),
                        f'Не нашли лого дистрибуции в шапке в шапке с локатором {MainPageLocators.HEADER_DISTRIB_SINGLE_LOGO}',
                    )
                else:
                    soft_assert.assert_true(
                        self.is_element_present(MainPageLocators.HEADER_SINGLE_LOGO),
                        f'Не нашли лого в шапке с локатором {MainPageLocators.HEADER_SINGLE_LOGO}',
                    )
                soft_assert.assert_true(
                    self.is_element_present(CataloguePageLocators.SEARCH_INPUT),
                    f'Не нашли строку поиска в шапке с локатором {CataloguePageLocators.SEARCH_INPUT}',
                )

    @allure.step('Проверка основных элементов сайдбара')
    def soft_check_sidebar(self, soft_assert: SoftAsserts):
        """Метод, для проверки сайдбара софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.BURGER_MOBILE),
                f'Не нашли кнопку открытия сайдбара с локатором {LeftMenuPageLocators.BURGER_MOBILE}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.LEFT_MENU),
                f'Не нашли сайдбар с локатором {LeftMenuPageLocators.LEFT_MENU}',
            )
            categories_header_locator = insert_data_into_locator(
                LeftMenuPageLocators.CATEGORIES_HEADER, self.driver.service_config.paths.categories
            )
            soft_assert.assert_true(
                self.is_element_present(categories_header_locator),
                f'Не нашли заголовок "Все категории" в сайдбаре с локатором {categories_header_locator}',
            )
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.CATEGORIES_LIST),
                f'Не нашли категории в сайдбаре с локатором {LeftMenuPageLocators.CATEGORIES_LIST}',
            )
            tags_header_locator = insert_data_into_locator(
                LeftMenuPageLocators.TAGS_HEADER, self.driver.service_config.paths.tags
            )
            soft_assert.assert_true(
                self.is_element_present(tags_header_locator, 15),
                f'Не нашли заголовок "Все теги" с локатором {tags_header_locator}',
            )
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.TAGS_LIST),
                f'Не нашли теги в сайдбаре с локатором {LeftMenuPageLocators.TAGS_LIST}',
            )

    def soft_details_check_sidebar_common(self, lang, soft_assert: SoftAsserts):
        """Метод содержит общие между сервисами проверки сайдбара Soft-assert-ами
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.NEW_CATEGORY, 5),
            f'Не нашли "Новые" в сайдбаре с локатором {LeftMenuPageLocators.NEW_CATEGORY}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.NEW_CATEGORY_COUNTER, 5),
            f'Не нашли счетчик у категории "Новые" в сайдбаре с локатором {LeftMenuPageLocators.NEW_CATEGORY_COUNTER}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.EDITORS_CHOICE, 5),
            f'Не нашли "Популярные" в сайдбаре с локатором {LeftMenuPageLocators.EDITORS_CHOICE}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.TAG_SHOW_ALL, 5),
            f'Не нашли кнопку "Посмотреть все" у блока "Все теги" в сайдбаре с локатором {LeftMenuPageLocators.TAG_SHOW_ALL}',
        )
        games_catalogue_locator = insert_data_into_locator(
            LeftMenuPageLocators.GAMES_CATALOGUE,
            f'{self.driver.service_config.domain_postfix}{self.driver.service_config.paths.all_games}',
        )
        soft_assert.assert_true(
            self.is_element_present(games_catalogue_locator, 5),
            f'Не нашли кнопку "Каталог игр" в сайдбаре с локатором {games_catalogue_locator}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.CONFIDENTIAL, 5),
            f'Не нашли кнопку "Политика конфиденциальности" в сайдбаре с локатором {LeftMenuPageLocators.CONFIDENTIAL}',
        )
        if lang == 'ru' or self.driver.games_service == ServiceNames.YANGO:
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.COPYRIGHT, 5),
                f'Не нашли копирайт в сайдбаре с локатором {LeftMenuPageLocators.COPYRIGHT}',
            )
        else:
            self.element_invisible(LeftMenuPageLocators.COPYRIGHT)

    @allure.step('Клик на кнопку "Активировать код" в сайдбаре каталога')
    def click_promocodes_button_in_catalogue_sidebar(self):
        promocode_button = self.get_visible_element(PromocodesLocators.PROMOCODES_ENTRY_POINT_CATALOGUE_SIDEBAR)
        self.hover_element(promocode_button)  # для стабильности клика
        self.click_through_action(promocode_button)

    @allure.step('Клик на кнопку "Активировать код" в бейдже профиля в каталоге')
    def click_promocodes_button_in_catalogue_balance_badge(self):
        promocode_button = self.get_visible_element(PromocodesLocators.PROMOCODES_ENTRY_POINT_CATALOGUE_BALANCE_BADGE)
        self.hover_element(promocode_button)  # для стабильности клика
        self.click_through_action(promocode_button)

    @allure.step('Проверка элементов футера')
    def soft_check_footer(self, soft_assert: SoftAsserts):
        """Метод, для проверки футера софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_BLOCK, 15),
            f'Не нашли главный блок футера с локатором {FooterLocators.FOOTER_BLOCK}',
        )

    @allure.step('Нажатие на кнопку открытия сайдбара')
    @retry((AssertionError, TimeoutException), tries=2, delay=2)
    def click_mobile_open_sidebar_btn(self):
        """Открываем сайдбар на тачах"""
        self.click_through(self.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
        assert self.is_element_present(LeftMenuPageLocators.MOBILE_LEFT_MENU_OPENED), 'Не открылся сайдбар'

    @allure.step('Получение ширины сайдбара')
    def get_sidebar_width(self):
        """Возвращает ширину сайдбара в пикселях"""
        sidebar = self.get_visible_element(LeftMenuPageLocators.SIDEBAR_EXPANDABLE)
        return sidebar.size['width']

    @allure.step('Закрытие сайдбара на мобилке')
    def click_mobile_close_sidebar(self):
        """Закрываем сайдбар на тачах"""
        self.click_through(self.get_present_element(LeftMenuPageLocators.CLOSE_SIDEBAR_BUTTON_MOBILE))
        self.element_invisible(LeftMenuPageLocators.CLOSE_SIDEBAR_BUTTON_MOBILE)

    @allure.step('Получение списка карточек игр')
    def get_game_cards(self, feed_block: WebElement = None, card_locator=None):
        """Получить все доступные карточки игр целого фида или внутри блока feed_block

        Args:
            feed_block: Родительский элемент для поиска карточек
            card_locator: Локатор карточек (по умолчанию GAME_CARD, для "Мои игры" используйте YOUR_GAME_CARD)
        """
        locator = card_locator or CataloguePageLocators.GAME_CARD
        cards = self.get_present_elements(locator, parent_element=feed_block)
        return [card for card in cards if card.is_displayed()]

    @allure.step('Проверка наличия категории "Промо" в сайдбаре')
    def check_promos_left_menu_category(self, lang, config):
        self.open_sidebar_if_needed()
        if lang == 'ru':
            with allure.step('Проверка наличия категории promos в списке на ru'):
                promos_category = self.get_visible_element(LeftMenuPageLocators.PROMOS_CATEGORY)
                assert (
                    promos_category.text == PROMOS_CATEGORY_NAME[lang]
                ), f'Текст категории promos {promos_category.text} не совпал с ожидаемым {PROMOS_CATEGORY_NAME[lang]}'
                element_color = promos_category.value_of_css_property('color')
                assert (
                    element_color == 'rgba(207, 207, 210, 1)'
                ), f'Цвет background-color {element_color} не совпал с ожидаемым {element_color}'
            with allure.step('Клик по promo категории'):
                promos_category.click()
                assert self.driver.current_url == config.start_url(
                    lang=lang, url=config.PROMOS_URL, skip_debug_flag=False
                ), f'Ожидали URL {config.PROMOS_URL} для страницы Скидок и акций, но получили {self.driver.current_url}'
        else:
            with allure.step('Проверка отсутствия категории promos в списке на com'):
                self.element_invisible(LeftMenuPageLocators.PROMOS_CATEGORY)

    @allure.step('Получение списка имен категорий в сайдбаре')
    def get_left_menu_categories_names(self):
        """Acquires texts of categories in left menu"""
        self.open_sidebar_if_needed()

        categories = self.driver.find_elements(*LeftMenuPageLocators.CATEGORY)
        return [x.text for x in categories if x.get_attribute('data-name') != 'promos']

    @allure.step('Проверка наличия категории "Новые" в сайдбаре')
    def check_new_left_menu_category(self):
        new_category = self.get_visible_element(LeftMenuPageLocators.NEW_CATEGORY)

        self.open_sidebar_if_needed()

        amount = ''
        for i in range(15):
            counter = self.get_visible_element(LeftMenuPageLocators.CATEGORY_COUNTER, parent_element=new_category)
            amount = counter.text
            if not amount:
                amount = counter.get_attribute('data-count')
            if amount:
                break
            if i == 14:
                assert amount, 'Не нашли счетчик новых игр или он был пустой'
        assert int(amount) > 0, 'Счетчик новых игр равен 0'

        background_color = counter.value_of_css_property('background-color')
        assert background_color != 'rgba(0, 0, 0, 1)', 'Фон счетчика новых игр черный, проверьте верстку'

    @allure.step('Получение элементов карточки игры')
    def get_game_card_elements(self, element, fast=False):
        name = self.get_visible_element(CataloguePageLocators.GAME_CARD_TITLE, parent_element=element)
        if not fast:
            rating = (
                self.get_visible_element(
                    CataloguePageLocators.GAME_CARD_POPULARITY_BADGE_RATING, parent_element=element
                )
                if element.find_elements(*CataloguePageLocators.GAME_CARD_POPULARITY_BADGE)
                else None
            )
            (developer,) = element.find_elements(*CataloguePageLocators.GAME_CARD_DEVELOPER) or [None]
            badges = element.find_elements(*CataloguePageLocators.GAME_CARD_BADGE_BASIC)
        else:
            rating, developer, badges = None, None, None
        return name, rating, developer, badges

    @allure.step('Открытие и проверка раздела legal {name_document_url}')
    def check_legal_documents(self, expected_data, name_document_url, is_footer=True, is_pdf=False):
        if is_footer:
            link_locator = insert_data_into_locator(locator=FooterLocators.FOOTER_LINK, data_to_add=name_document_url)
        else:
            link_locator = expected_data.locator
        expected_link = self.get_visible_element(link_locator)
        current_open_pages = self.get_current_windows()
        with allure.step(f'Клик на ссылку {name_document_url}'):
            expected_link.click()
        with allure.step('Проверка, что открылась новая вкладка'):
            self.new_window_opened(current_open_pages)
            self.switch_to_window(-1)
        with allure.step(f'Проверка, что в url есть значение {expected_data.url}'):
            self.wait_string_in_url(expected_data.url)
        if not is_pdf:
            with allure.step(f'Проверка, что отобразился хедер {expected_data.header}'):
                header_text = self.get_visible_element(ExternalElementsLocators.LEGAL_DOCUMENTS_HEADER).text
                assert (
                    expected_data.header == header_text
                ), f'Фактический текст {header_text} не совпал с ожидаемым {expected_data.header}'

    @allure.step('Проверка отображения РСЯ рекламы в каталоге')
    def assert_adv_after_games_is_presented(self, fakegeo=None):
        locator = get_catalogue_adv_locator(self.driver, fakegeo=fakegeo)
        try:
            self.scroll_to_visible_web_element(locator=locator, timeout=10, align_to_top=False)
            with allure.step('Реклама отобразилась'):
                adv_is_displayed = True
        except (TimeoutException, AssertionError, StaleElementReferenceException):
            with allure.step('Реклама не отобразилась, возвращаем неудачку'):
                adv_is_displayed = False
        return adv_is_displayed

    @allure.step('Проверка расположения рекламы в фиде (порядок блоков)')
    def check_adv_block_placement_in_feed(self, place: str):
        if self.driver.is_mobile and place == 'main_feed':
            # индекс считаем с нуля, указываем ожидаемое минимальное расположение рекламы в фиде
            min_expected_adv_index = 2
        else:
            min_expected_adv_index = 1
        index_of_found_adv = None
        adv_attribute = ADV_ATTRIBUTE
        new_adv_attribute = NEW_ADV_ATTRIBUTE

        all_blocks = self.get_present_elements(CataloguePageLocators.FEED_BLOCK_UNIVERSAL)
        for index, block in enumerate(all_blocks):
            try:
                block_data_testid = block.get_attribute('data-testid')
            except StaleElementReferenceException:
                # если элемент устарел - пропускаем
                continue
            if adv_attribute in block_data_testid or new_adv_attribute in block_data_testid:
                index_of_found_adv = index
                break
        assert index_of_found_adv is not None, (
            f'Не определили рекламный блок среди блоков фида, нужно '
            f'проверить используемые критерии поиска ("{adv_attribute}" или "{new_adv_attribute}")'
        )
        assert index_of_found_adv >= min_expected_adv_index, (
            f'Ожидали рекламу увидеть не раньше блока #{min_expected_adv_index + 1}, '
            f'но по факту получили на #{index_of_found_adv + 1} месте'
        )

    @allure.step('Проверка отображения Google рекламы в каталоге')
    def assert_google_adv_after_games_is_presented(self):
        google_block_locator = CatalogueAdvLocators.FEED_MONETIZATION_GPT
        rsy_block_locator = CatalogueAdvLocators.FEED_MONETIZATION_ITEM

        try:
            self.scroll_to_visible_web_element(locator=google_block_locator, timeout=10, align_to_top=True)
            wait_for_adv_load = 11 if self.driver.is_int_service else 5
            # Ждем 5-11 секунд загрузку рекламы после скролла.
            # При водопаде меняется класс рекламы с гугл на РСЯ,
            # Нужно это отловить, иначе тест будет зеленый для РСЯ и Гугл реклам
            time.sleep(wait_for_adv_load)
            try:
                with allure.step('Проверяем отображение гугл рекламы после скролла к блоку'):
                    self.get_visible_elements(locator=google_block_locator)
                    adv_is_displayed = True
            except TimeoutException:
                with allure.step('Не получили Гугл рекламу, проверяем РСЯ'):
                    self.get_visible_elements(locator=rsy_block_locator)
                    with allure.step('Отобразилась РСЯ реклама'):
                        adv_is_displayed = False
        except (TimeoutException, AssertionError, StaleElementReferenceException):
            with allure.step('Никакая реклама не отобразилась, возвращаем неудачку'):
                adv_is_displayed = False
        return adv_is_displayed

    @allure.step('Проверка наличия google рекламы')
    def check_google_adv_with_retries(self, block_number=1, max_count_of_attempts=5):
        is_adv_displayed = False
        num_of_current_attempt = 1

        while is_adv_displayed is False and num_of_current_attempt <= max_count_of_attempts:
            with allure.step(f'Проверяем, что блок с играми #{block_number} отображается и скроллим к нему'):
                if self.driver.is_mobile:
                    games_section_locator = insert_data_into_locator(
                        CataloguePageLocators.FEED_GROUP_NUMBERED_TOUCH, block_number
                    )
                else:
                    games_section_locator = insert_data_into_locator(
                        CataloguePageLocators.FEED_GROUP_NUMBERED, block_number
                    )
                try:
                    self.scroll_feed_for_specific_block(
                        locator=games_section_locator, scroll_per_try=2, align_to_top=False
                    )
                except (TimeoutException, AssertionError):
                    # в случае неудачи скролла - продолжаем и переходим к следующей попытке
                    pass

            is_adv_displayed = self.assert_google_adv_after_games_is_presented()
            block_number += 2
            num_of_current_attempt += 1

        assert is_adv_displayed, f'Не получилось поймать Google рекламу после {max_count_of_attempts} попыток'

    @allure.step('Проверка наличия РСЯ рекламы')
    def check_yandex_adv_with_retries(self, block_number=1, max_count_of_attempts=3, fakegeo=None):
        is_adv_displayed = False
        num_of_current_attempt = 1

        while is_adv_displayed is False and num_of_current_attempt <= max_count_of_attempts:
            if self.driver.is_mobile:
                games_section_locator = insert_data_into_locator(
                    CataloguePageLocators.FEED_GROUP_NUMBERED_TOUCH, block_number
                )
            else:
                games_section_locator = insert_data_into_locator(
                    CataloguePageLocators.FEED_GROUP_NUMBERED, block_number
                )
            with allure.step(f'Проверяем, что блок с играми #{block_number} отображается и скроллим к нему'):
                self.scroll_feed_for_specific_block(locator=games_section_locator, scroll_per_try=2, align_to_top=False)
            is_adv_displayed = self.assert_adv_after_games_is_presented(fakegeo=fakegeo)
            block_number += 2
            num_of_current_attempt += 1

        assert is_adv_displayed, f'Не получилось найти рекламу после {max_count_of_attempts} попыток'

    @allure.step('Проверка, что в ленте реклама НЕ отображается')
    def check_ad_is_not_visible(self):
        try:
            ad = self.get_visible_element(locator=CatalogueAdvLocators.FEED_BLOCK_MONETIZATION, timeout=3)
            assert not ad.is_displayed(), 'В каталоге отображается рекламный блок при отключении рекламы'
        except TimeoutException:
            self.element_invisible(locator=CatalogueAdvLocators.FEED_BLOCK_MONETIZATION)
            self.element_invisible(locator=CatalogueAdvLocators.FEED_AD_GROUP)

    @allure.step('Нажатие на рекламу {locator}')
    @retry((TimeoutException, StaleElementReferenceException, MoveTargetOutOfBoundsException), tries=3, delay=1)
    def click_on_adv(self, locator, expected_num_of_windows=2):
        self.click_through_action_with_offset_by_locator(locator=locator, x_offset=50, y_offset=11)
        try:
            WebDriverWait(self.driver, 5).until(EC.number_of_windows_to_be(expected_num_of_windows))
        except TimeoutException:
            self.click_through_action_with_offset_by_locator(locator=locator, x_offset=300, y_offset=50)

    @allure.step('Скролл экрана до блока рекламы')
    @retry((TimeoutException, StaleElementReferenceException), tries=3, delay=1)
    def scroll_screen_for_ad_block_visible(self, ad_block_locator=CatalogueAdvLocators.FEED_BLOCK_MONETIZATION):
        self.scroll_screens(1)
        self.get_visible_element(ad_block_locator, timeout=15)
        adv_block = self.element_clickable(ad_block_locator, timeout=7)
        self.scroll_to_web_element(adv_block, align_to_top=True)
        time.sleep(5)  # сложно дождаться контента рекламы из-за динамической подгрузки
        self.hover_element(adv_block)

    @allure.step('Ждем отображение гридовой РСЯ рекламы')
    def wait_for_grid_adv(self):
        self.element_invisible(GridAdvLocators.GRID_TILE_SKELETON)
        grid_adv_blocks = self.get_visible_elements(GridAdvLocators.GRID_ADV_ELEMENT, timeout=7)
        return grid_adv_blocks

    @allure.step('Проверяем, что в каталоге grid-реклама не видна')
    def check_grid_adv_is_invisible(self):
        self.element_invisible(GridAdvLocators.GRID_TILE_SKELETON, timeout=1)
        self.element_invisible(GridAdvLocators.GRID_ADV_ELEMENT, timeout=1)

    @retry(TimeoutException, tries=2, delay=0.1, logger=None)
    @allure.step('Скролл экрана до блока фида с локатором {locator}')
    def scroll_feed_for_specific_block(self, locator: tuple, scroll_per_try=1, align_to_top=False):
        """
        Скролл фида каталога в поиске нужного локатора (например, блока).
        Метод умеет работать с кнопкой Рефреша фида при проблемах загрузки ленты
        """
        self.scroll_to_see(locator=locator, retries=scroll_per_try)
        try:
            self.scroll_to_visible_web_element(locator=locator, align_to_top=align_to_top)
        except TimeoutException:
            self.click_update_button_if_visible()
            self.scroll_to_visible_web_element(locator=locator, align_to_top=align_to_top)

    def click_update_button_if_visible(self):
        update_buttons = self.driver.find_elements(*CataloguePageLocators.FEED_UPDATE_BUTTON)
        if update_buttons:
            self.click_through(update_buttons[0])
            self.element_invisible(CataloguePageLocators.FEED_UPDATE_BUTTON, timeout=5)

    @allure.step('Нажатие на блок с рекламой')
    def click_catalogue_ads(self):
        clickable_locator = get_catalogue_adv_locator(self.driver)
        self.scroll_to_visible_web_element(locator=clickable_locator, align_to_top=False)
        self.click_on_adv(clickable_locator)

    def expand_all_categories_and_tags(self):
        # метод используется для тестов, адаптированных и для десктопа, и для тачей
        if self.driver.is_mobile:
            self.click_mobile_open_sidebar_btn()

    @allure.step('Клик на ссылку в панели ссылок бокового меню')
    def click_left_panel_link(self, locator):
        # Метод скроллит до панели ссылок в левом боковом меню в каталоге и кликает на указанную в локаторе
        self.expand_all_categories_and_tags()
        self.scroll_to_visible_web_element(LeftMenuPageLocators.LEFT_PANEL_LINKS)
        self.element_clickable(locator).click()

    @allure.step('Открытие раздела всех тегов')
    def show_all_tags(self):
        self.element_clickable(LeftMenuPageLocators.TAG_SHOW_ALL).click()
        self.get_visible_element(LeftMenuPageLocators.TAGS_PAGE_HEADER)
        tags = self.get_visible_elements(LeftMenuPageLocators.TAGS_PAGE_ONE_TAG)
        return tags

    @allure.step('Поиск игры по тексту {text}')
    def search_games(self, text):
        self.wait_for_complete_page_load()
        if self.driver.is_mobile:
            try:
                self.element_clickable(CataloguePageLocators.SEARCH_INPUT_BEFORE_CLICK, timeout=6).click()
            except TimeoutException:
                pass  # try-except здесь нужен на случай, если попап поиска открыт
            search_input_after_click = self.element_clickable(CataloguePageLocators.SEARCH_INPUT_AFTER_CLICK, timeout=5)
            search_input_after_click.send_keys(text)
            search_input_after_click.send_keys(Keys.ENTER)
        else:
            search_input = self.element_clickable(CataloguePageLocators.SEARCH_INPUT, timeout=6)
            search_input.send_keys(text)
            self.click_retry(CataloguePageLocators.SEARCH_BUTTON)
        time.sleep(2)  # due to RPS limiter in testing

    @allure.step('Очистка поля ввода поиска')
    def clear_search_field(self):
        if self.driver.is_mobile:
            self.driver.execute_script("window.scrollTo(0, 0)")
            search = self.element_clickable(CataloguePageLocators.SEARCH_INPUT_BEFORE_CLICK)
            search.click()
            search = self.element_clickable(CataloguePageLocators.SEARCH_INPUT_AFTER_CLICK)
            search.send_keys([Keys.BACKSPACE for _ in range(100)])
        else:
            self.find_element_and_click(CataloguePageLocators.CROSS_BUTTON)

    @allure.step('Ожидание загрузки баланса в шапке страницы')
    def wait_currency_loading(self):
        """
        Метод ожидает, пока прокрутится спиннер в шапке и отобразится иконка янов и их количество
        Возвращает - количество янов
        """
        self.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY)
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)
        yans_amount_text = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_AMOUNT).text
        assert (
            yans_amount_text.isdigit()
        ), f'Полученное значение количества янов не является числовым: "{yans_amount_text}"'
        return int(yans_amount_text)

    @allure.step('Открытие случайной игры из каталога')
    def open_random_game(self):
        """
        Метод для открытия произвольной игры из каталога. Работает как с главной, так и из категории/поиска
        """
        hide_shortcut_popup(self.driver)
        self.wait_for_complete_page_load()
        feed_block = self.get_visible_element(CataloguePageLocators.GAME_CARD_RECOMMENDED_LIST)
        game_cards = self.get_game_cards(feed_block=feed_block)
        random_game = random.choice(game_cards)
        self.scroll_to_web_element(random_game, align_to_top=False)
        element = self.get_visible_element(CataloguePageLocators.GAME_CARD_GRAPHIC_URL, parent_element=random_game)
        self.click_through(element)
        self.number_of_windows_to_be(2)

    @allure.step('Открытие игры из блока shorts_like')
    def click_on_game_card_in_shorts_like(self):
        """
        Метод для открытия игры из блока shorts-like
        """
        shorts_block = self.get_visible_element(CataloguePageLocators.FEED_BLOCK_SHORTS)
        self.get_game_cards(feed_block=shorts_block)[0].click()

    @allure.step('Открытие случайной категории из сайдбара')
    def open_random_category(self):
        """
        Метод для открытия произвольной категории из сайдбара. Работает как с главной, так и из категории/поиска
        """
        self.expand_all_categories_and_tags()
        categories = [
            category
            for category in self.get_left_menu_categories()
            if category.get_attribute('data-name') not in CATEGORIES_NOT_FOR_RANDOM_OPENING
        ]
        chosen_category = random.choice(categories)
        self.scroll_to_web_element(chosen_category)
        chosen_category.click()
        return chosen_category

    @allure.step('Открытие случайной категории из хабовой страницы]')
    def open_random_category_hub_page(self):
        """
        Метод для открытия произвольной категории из хабовой страницы.
        """
        categories = self.get_visible_elements(CategoryHubPageLocators.CATEGORIES)
        chosen_category = random.choice(categories)
        self.scroll_to_web_element(chosen_category)
        chosen_category.click()
        return chosen_category

    @allure.step('Получаем ссылку на манифест')
    def get_manifest_url(self):
        return self.get_present_element(MainPageLocators.MANIFEST_LINK).get_attribute('href')

    @allure.step('Получаем текст дисклеймера на странице категории Казино')
    def casino_disclaimer_text_on_catalogue(self):
        return self.get_visible_element(CataloguePageLocators.CASINO_DISCLAIMER, 10).text

    @allure.step('Получаем текст дисклеймера казино в окне информации об игре из каталога')
    def casino_disclaimer_text_on_game_info_page(self, lang):
        # Разное поведение на разныз доменах (где-то блок в свернутом состоянии, а где-то наоборот)
        if self.driver.is_mobile and lang == 'ru' or self.driver.games_service == ServiceNames.PLAYHOP:
            self.get_visible_element(AppPageLocators.FEATURES_TITLE).click()
        return self.get_visible_element(CataloguePageLocators.GAME_CARD_CASINO_DISCLAIMER, 10).text

    @allure.step('Проверяем наличие атрибута alt в картинках игр каталога')
    def check_for_empty_alt(self, feed_block: WebElement = None):
        games_cards = self.get_game_cards(feed_block=feed_block)
        pairs = collect_title_alt_pairs(
            games_cards, CataloguePageLocators.GAME_CARD_IMAGE, CataloguePageLocators.GAME_CARD_IMAGE, page=self
        )
        assert_text_pairs(pairs)

    @allure.step('Проверяем наличие атрибута alt в промо картинках')
    def check_for_empty_alt_promo(self):
        promo_cards = self.get_visible_elements(PromosPageLocators.PROMO_CARD_CONTENT)
        pairs = collect_title_alt_pairs(
            promo_cards, PromosPageLocators.PROMO_CARD_PROMO_TITLE, PromosPageLocators.PROMO_CARD_IMG, page=self
        )
        assert_text_pairs(pairs)

    @allure.step('Получение значений мета-тегов title, description')
    def get_seo_meta_values(self) -> tuple[str, str]:
        title = self.get_present_element(CataloguePageLocators.SEO_META_TITLE).get_attribute('content')
        description = self.get_present_element(CataloguePageLocators.SEO_META_DESCRIPTION).get_attribute('content')
        description_og = self.get_present_element(CataloguePageLocators.SEO_META_DESCRIPTION_OG).get_attribute(
            'content'
        )

        assert title, 'Значение meta title не должно быть пустым'
        assert description, 'Значение meta description не должно быть пустым'
        assert description == description_og, 'Значения description и og:description должны совпадать'
        return title, description

    @allure.step('Проверяем элементы seo_header, seo_title, seo_description')
    def check_seo_text_for_robot(self, actual_header_locator, expected_header, expected_title, expected_description):
        with allure.step('Проверяем наличие элементов и получаем их тексты'):
            actual_header = self.get_visible_element(actual_header_locator).text
            actual_title, actual_description = self.get_seo_meta_values()
        self.soft_check_text_seo_element(
            actual_header, expected_header, actual_title, expected_title, actual_description, expected_description
        )

    @allure.step('Проверяем тексты элементов header, title, description')
    def soft_check_text_seo_element(
        self, actual_header, expected_header, actual_title, expected_title, actual_description, expected_description
    ):
        with allure.step('Проверяем тексты найденных элементов'):
            soft = SoftAsserts()
            soft.assert_true(
                actual_header == expected_header,
                f'Не совпал текст хедера. Ожидали {expected_header}, получили {actual_header}',
            )
            soft.assert_true(
                actual_title == expected_title,
                f'Не совпал текст title. Ожидали {expected_title}, получили {actual_title}',
            )
            soft.assert_true(
                actual_description == expected_description,
                f'Не совпал текст поля content у meta description. Ожидали {expected_description}, получили {actual_description}',
            )
            soft.assert_all()

    @allure.step('Проверка пина блока категории')
    def soft_check_category_block_pin(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.are_elements_visible(CataloguePageLocators.FEED_SECTION_CATEGORIZED_TITLE),
            'Вероятно, блок категории в ленте не запинен. Перепроверить руками с параметром запина, что блок с категорией отображается первым в ленте',
        )

    @allure.step('Получение названия блока каталога')
    def get_feed_section_name(self, feed_block: WebElement = None, timeout: float = 5, recommended=False):
        if recommended:
            return self.get_visible_element(
                CataloguePageLocators.FEED_RECOMMENDED_SECTION_NAME, parent_element=feed_block, timeout=timeout
            ).text
        else:
            return self.get_visible_element(
                CataloguePageLocators.FEED_SECTION_NAME, parent_element=feed_block, timeout=timeout
            ).text

    @allure.step(
        'Проверка, что в ленте каталога только ожидаемые типы блоков (suggested, monetization, feed_block_hits)'
    )
    @retry(StaleElementReferenceException, tries=2, delay=2, logger=None)
    def soft_check_expected_block_types_in_feed(self, soft_assert: SoftAsserts):
        blocks = self.get_present_elements(CataloguePageLocators.FEED_BLOCK_UNIVERSAL)
        blocks = blocks[:10]  # проверяем первые 10 блоков
        expected_block_types = [
            FEED_BLOCK_SUGGESTED,
            ADV_ATTRIBUTE,
            NEW_ADV_ATTRIBUTE,
        ]
        if self.driver.is_mobile:
            expected_block_types.append(FEED_BLOCK_HITS)
        if 'yandex.ru/games' in self.driver.current_url:
            expected_block_types.append(FEED_BLOCK_PARTNER_EVENTS)  # на время действия акции с Т-Банком
        for block in blocks:
            block_data_testid = block.get_attribute('data-testid')
            soft_assert.assert_true(
                any(expected_data_testid in block_data_testid for expected_data_testid in expected_block_types),
                f'Получили неожиданный тип блока в фиде игр: "{block_data_testid}"',
            )

    @staticmethod
    @allure.step('Проверка наличия названия категории в ожидаемом списке')
    def soft_check_feed_name_in_expected_list(soft_assert: SoftAsserts, name: str, expected_categories: list):
        soft_assert.assert_true(
            name in expected_categories,
            f'Найдено название категории "{name}" вне ожидаемого списка категорий ({expected_categories})',
        )

    @allure.step('Проверка числа ожидаемых игр в блоке {block_name}')
    def soft_check_games_cards_count(
        self, soft_assert: SoftAsserts, block_name, feed_block: WebElement, expected_count: int
    ):
        cards = self.get_game_cards(feed_block=feed_block)
        soft_assert.assert_true(
            len(cards) >= expected_count,
            f'Ожидали не менее {expected_count} карточек в блоке {block_name}, но получили {len(cards)}',
        )

    @allure.step('Проверка ссылки на категорию в блоке {block_name}')
    def soft_check_show_all_block_link(
        self, soft_assert: SoftAsserts, config, block_name, categorized_block: WebElement, lang: str = 'ru'
    ):
        show_all = self.get_visible_element(
            CataloguePageLocators.FEED_SECTION_CATEGORIZED_TITLE, parent_element=categorized_block
        )
        show_all_href = clear_url_from_params(show_all.get_attribute('href'))
        soft_assert.assert_in(
            show_all_href,
            config.CATEGORY_LINKS[lang],
            f'Появилась неожиданная ссылка на категории: {show_all_href} в блоке {block_name}',
        )

    @allure.step('Проверка элементов прокрутки в карусели блока {block_name}')
    def soft_check_transition_elements_in_categorized_block(
        self, soft_assert: SoftAsserts, block_name, categorized_block: WebElement, lang: str = 'ru'
    ):
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.TRANSITION_CONTROL, parent_element=categorized_block),
            f'Не нашли карточку для перехода "Еще" ({CataloguePageLocators.TRANSITION_CONTROL}) в блоке {block_name}',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.TRANSITION_BUTTON_LEFT, parent_element=categorized_block),
            f'Не нашли стрелку для скролла налево ({CataloguePageLocators.TRANSITION_BUTTON_LEFT}) в блоке {block_name}',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.TRANSITION_BUTTON_RIGHT, parent_element=categorized_block),
            f'Не нашли стрелку для скролла направо ({CataloguePageLocators.TRANSITION_BUTTON_RIGHT}) в блоке {block_name}',
        )

        transition_control_text = self.get_visible_element(
            CataloguePageLocators.TRANSITION_CARD_TEXT, parent_element=categorized_block
        ).get_attribute('textContent')

        match lang:
            case 'ru':
                pattern = '^Ещё \\d+ игр[а-я]*$'
            case 'de':
                pattern = '^\\d+ mehr Spiele*$'
            case 'es':
                pattern = '^\\d+ más juegos*$'
            case _:
                pattern = '^\\d+ more games*$'

        transition_text_pattern = re.compile(pattern)
        soft_assert.assert_true(
            transition_text_pattern.match(transition_control_text),
            f'Текст в карточке перехода "Еще" для блока {block_name} должен был соответствовать {transition_text_pattern}, а получили "{transition_control_text}"',
        )

    @allure.step('Проверка блока категории в фиде')
    def soft_check_categorized_block(self, soft_assert: SoftAsserts, config, block: WebElement, lang: str = 'ru'):
        name = self.get_feed_section_name(feed_block=block)
        with allure.step(f'Проверка блока {name} в фиде'):
            # добавляем к GAME_CATEGORIES категории, которых нет в боковом меню
            self.soft_check_feed_name_in_expected_list(
                soft_assert=soft_assert, name=name, expected_categories=GAME_CATEGORIES[lang] + ['Cruel']
            )
            self.soft_check_show_all_block_link(
                soft_assert=soft_assert, config=config, block_name=name, categorized_block=block, lang=lang
            )

            expected_cards_amount = (
                AMOUNT_OF_CARDS_IN_FEED_CATEGORY_MOBILE if self.driver.is_mobile else AMOUNT_OF_CARDS_IN_FEED_CATEGORY
            )

            self.soft_check_games_cards_count(
                soft_assert=soft_assert, block_name=name, feed_block=block, expected_count=expected_cards_amount
            )

            if not self.driver.is_mobile:
                self.soft_check_transition_elements_in_categorized_block(
                    soft_assert=soft_assert, block_name=name, categorized_block=block, lang=lang
                )

    @allure.step('Проверка блока Рекомендованных игр в фиде')
    def soft_check_suggested_block(self, soft_assert: SoftAsserts, block: WebElement, lang: str = 'ru'):
        name = self.get_feed_section_name(feed_block=block, recommended=True)
        recommended_block_name = (
            RECOMMENDED_CATEGORY_NAME_MOBILE if self.driver.is_mobile else RECOMMENDED_CATEGORY_NAME
        )
        soft_assert.assert_in(
            recommended_block_name[lang],
            name,
            f'Название категории должно содержать {recommended_block_name[lang]}, но получили: "{name}"',
        )

        games_in_first_block, _ = get_expected_amount_of_game_card_in_suggested_block(self.driver)

        self.soft_check_games_cards_count(
            soft_assert=soft_assert, block_name=name, feed_block=block, expected_count=games_in_first_block
        )

    @allure.step('Получение списка из нескольких блоков в каталоге')
    def get_feed_blocks_to_check(self, block_locator: tuple, min_loaded_blocks_count: int, blocks_to_check: int):
        feed_blocks = self.get_visible_elements(block_locator)
        assert len(feed_blocks) >= min_loaded_blocks_count, (
            f'Должны были проскроллить минимум {min_loaded_blocks_count} блоков типа "{block_locator}", '
            f'но загрузили только {len(feed_blocks)} блоков в фиде.'
        )
        feed_blocks = feed_blocks[:blocks_to_check]  # проверяем только первые blocks_to_check блоков (2-5)
        return feed_blocks

    @allure.step('Проверка загруженных categorized и suggested блоков игр в фиде')
    def soft_check_catalogue_feed_sections(self, soft_assert, config, lang):
        from pages.catalogue.partners_events_page import PartnerEventsFeedBlockPage

        min_loaded_blocks_count = 3
        blocks_locators = [
            (CataloguePageLocators.FEED_BLOCK_SUGGESTED, 3),
        ]
        if 'yandex.ru/games' in self.driver.current_url:
            # на время действия акции с Т-Банком
            blocks_locators.append((PartnerFeedBlockLocators.BLOCK, 1))
        for block_locator, blocks_to_check in blocks_locators:
            min_loaded_blocks_count = 1 if block_locator == PartnerFeedBlockLocators.BLOCK else min_loaded_blocks_count
            feed_blocks = self.get_feed_blocks_to_check(
                block_locator, min_loaded_blocks_count=min_loaded_blocks_count, blocks_to_check=blocks_to_check
            )
            for block in feed_blocks:
                match block_locator:
                    case CataloguePageLocators.FEED_BLOCK_CATEGORIZED:
                        self.soft_check_categorized_block(
                            soft_assert=soft_assert, config=config, block=block, lang=lang
                        )
                    case CataloguePageLocators.FEED_BLOCK_SUGGESTED:
                        self.soft_check_suggested_block(soft_assert=soft_assert, block=block, lang=lang)
                    case PartnerFeedBlockLocators.BLOCK:
                        soft = SoftAsserts()
                        PartnerEventsFeedBlockPage(self.driver).soft_check_partner_event_block(soft_assert=soft)
                        soft.assert_all()

    @allure.step('Проверка загруженных блоков игр на странице тега')
    def soft_check_tag_feed_section(self, soft_assert: SoftAsserts, name: str):
        min_loaded_blocks_count = 2
        games_in_first_block, _ = get_expected_amount_of_game_card_in_suggested_block(self.driver)

        feed_blocks = self.get_feed_blocks_to_check(
            CataloguePageLocators.FEED_BLOCK_SUGGESTED,
            min_loaded_blocks_count=min_loaded_blocks_count,
            blocks_to_check=min_loaded_blocks_count,
        )

        # проверка первого блока
        self.soft_check_games_cards_count(
            soft_assert=soft_assert,
            block_name=name,
            feed_block=feed_blocks[0],
            expected_count=games_in_first_block,
        )

    @allure.step('Переключение на страницу каталога {new_page}')
    def change_catalogue_page(self, new_page: str):
        element = get_elem_for_pages(new_page)
        if new_page == 'tag':
            with allure.step('Скролл и клик на тег'):
                tags = self.get_visible_elements(element)
                self.scroll_to_web_element(tags[1], align_to_top=False)
                tags[1].click()
        else:
            with allure.step(f'Клик по элементу {new_page}'):
                self.get_visible_element(element).click()
        return CataloguePage(self.driver)

    @allure.step('Открыть окно с информацией об игре')
    def open_app_page(self, game_card: WebElement = None):
        self.element_clickable(CataloguePageLocators.GAME_CARD_INFO, timeout=5, parent_element=game_card).click()
        return AppPage(self.driver)

    @allure.step('Открытие попапа паспорта')
    def open_passport_popup(self, custom_locator: tuple[By, str] = None) -> PassportPopup:
        locator = custom_locator if custom_locator else PassportMenuLocators.USER_ACCOUNT_CONTENT
        passport_user_entrypoint = self.get_visible_element(locator)
        passport_user_entrypoint.click()
        return PassportPopup(self.driver)

    @allure.step('Получение элемента заголовка блока тегов в сайдбаре')
    def get_sidebar_tags_header_element(self):
        tags_header_locator = insert_data_into_locator(
            LeftMenuPageLocators.TAGS_HEADER, self.driver.service_config.paths.tags
        )
        return self.get_visible_element(tags_header_locator, 15)

    @allure.step('Получение списка элементов {locator} в сайдбаре')
    def get_elements_from_sidebar(self, locator):
        left_menu_element = self.open_sidebar()
        return left_menu_element.find_elements(*locator)

    @allure.step('Получение элемента {locator} в сайдбаре')
    def get_element_from_sidebar(self, locator):
        left_menu_element = self.open_sidebar()
        return self.get_visible_element(locator, parent_element=left_menu_element)

    @allure.step('Получение блока категорий в сайдбаре')
    def get_left_menu_categories_header(self):
        self.open_sidebar_if_needed()

        categories_header_locator = insert_data_into_locator(
            LeftMenuPageLocators.CATEGORIES_HEADER, self.driver.service_config.paths.categories
        )
        return self.get_visible_element(categories_header_locator)

    @allure.step('Получение текста заголовка блока категорий в сайдбаре')
    def get_left_menu_categories_header_text(self):
        self.open_sidebar_if_needed()

        return self.get_left_menu_categories_header().text

    @allure.step('Удаление игры из списка "Мои игры"')
    def delete_your_games(self, lang):
        change_button_locator = insert_data_into_locator(
            CataloguePageLocators.YOUR_GAME_CHANGE_AND_DONE_BUTTON_PER_LANG, CHANGE_BUTTON_TEXTS[lang]
        )
        self.get_visible_element(change_button_locator).click()

        self.element_clickable(CataloguePageLocators.YOUR_GAME_DELETE_BUTTON).click()

        done_button_locator = insert_data_into_locator(
            CataloguePageLocators.YOUR_GAME_CHANGE_AND_DONE_BUTTON_PER_LANG, DONE_BUTTON_TEXTS[lang]
        )
        done_button = self.get_visible_element(done_button_locator)

        done_button.click()
        time.sleep(5)

    @allure.step('Открытие списка языков в сайдбаре и выбор языка {lang_name}')
    def select_sidebar_lang(self, lang_name: str):
        lang_locator = insert_data_into_locator(LeftMenuPageLocators.LANG_SELECTOR_ITEM, lang_name)

        if self.driver.is_mobile:
            self.click_mobile_open_sidebar_btn()

        lang_selector = self.element_clickable(LeftMenuPageLocators.LANG_SELECTOR)
        self.scroll_to_web_element(lang_selector)
        lang_selector.click()

        lang_button = self.get_visible_element(lang_locator)
        self.click_through(lang_button)

        self.wait_for_staleness(lang_selector)
        self.driver.refresh()

    @allure.step('Проверка выбора языка {lang_name} в селекторе языка')
    def check_lang_selector(self, lang_name: str):
        if self.driver.is_mobile:
            self.click_mobile_open_sidebar_btn()
        else:
            self.open_sidebar_if_needed()
        lang_selector = self.get_visible_element(LeftMenuPageLocators.LANG_SELECTOR)
        assert (
            lang_selector.text == lang_name
        ), f'В селекторе языка ожидался текст "{lang_name}", фактический: "{lang_selector.text}"'

    @allure.step('Получение текущего языка в атрибутах страницы')
    def get_current_lang_attr(self):
        root_element = self.get_visible_element(MainPageLocators.HTML_ELEMENT)
        return root_element.get_attribute('lang')

    @allure.step('Открытие страницы Best Games')
    def open_best_games_page(self):
        self.open_sidebar_if_needed()
        best_games_link = PlayhopCataloguePageLocators.BEST_GAMES_LINK
        self.click_left_panel_link(best_games_link)

    @allure.step('Открытие хабовой страницы "Все игры"')
    def open_all_games_page(self):
        self.expand_all_categories_and_tags()
        games_catalogue_locator = insert_data_into_locator(
            LeftMenuPageLocators.GAMES_CATALOGUE,
            f'{self.driver.service_config.domain_postfix}{self.driver.service_config.paths.all_games}',
        )
        self.scroll_to_visible_web_element(locator=games_catalogue_locator)
        self.element_clickable(games_catalogue_locator).click()
        return CataloguePage(self.driver)

    @allure.step('Нажатие на кнопку информации об игре')
    def click_game_info(self):
        self.find_element_and_click(CataloguePageLocators.GAME_CARD_INFO)

    @allure.step('Проверка отображения активности элемента в боковом меню')
    def check_sidebar_element_active(self, direction_name):
        all_games_btn = self.get_visible_element(MainPageLocators.TO_ALL_GAMES)
        is_all_games_active = 'active' in all_games_btn.get_attribute('class')

        if direction_name in [MainPageLocators.HEADER_LOGO, MainPageLocators.TO_ALL_GAMES]:
            assert is_all_games_active, f'Кнопка "Все игры" в боковом меню не активна после клика на {direction_name}'
        else:
            element = self.get_visible_element(direction_name)
            is_element_active = 'active' in element.get_attribute('class')
            assert not is_all_games_active, f'Кнопка "Все игры" в боковом меню активна после клика на {direction_name}'
            assert is_element_active, f'Кнопка {direction_name} в боковом меню неактивна после клика на нее'

    @allure.step('Проверка элементов ленты каталога')
    def soft_check_feed(self, soft_assert: SoftAsserts):
        """Метод, для базовой проверки отображения фида софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.FEED),
            f'Не нашли ленту с играми в каталоге с локатором {CataloguePageLocators.FEED}',
        )

    @allure.step('Получение списка id игр со страницы каталога')
    def get_games_app_ids(self, config, feed_only: bool = False):
        locator = (
            CataloguePageLocators.GAME_CARD_GRAPHIC_FEED if feed_only else CataloguePageLocators.GAME_CARD_GRAPHIC_URL
        )
        game_cards = self.get_present_elements(locator)
        game_urls = [game.get_attribute('href') for game in game_cards]
        game_ids = [game.split(config.service_config.paths.app + '/')[1] for game in game_urls]
        return [int(game) for game in game_ids]

    @allure.step('Получение шапки страницы каталога')
    def get_header_element(self):
        return self.get_visible_element(CataloguePageLocators.HEADER, 5)

    @allure.step('Получение списка элементов навбара')
    def get_navbar_elements(self):
        return get_navbar_elements(self.driver, CataloguePageLocators.HEADER)

    @allure.step('Получение списка категорий в сайдбаре')
    def get_left_menu_categories(self):
        """Acquires texts of categories in left menu"""
        self.open_sidebar_if_needed()

        return [
            x
            for x in self.driver.find_elements(*LeftMenuPageLocators.CATEGORY)
            if x.get_attribute('data-name') != 'promos'
        ]

    @allure.step('Проверка названия категории {category_name} в заголовке на странице категории')
    def check_category_name(self, category_name, case_sensitive=True):
        name = self.get_feed_section_name(timeout=10)
        if not case_sensitive:
            category_name, name = category_name.lower(), name.lower()
        assert normalize('NFKD', category_name) in normalize(
            'NFKD', name
        ), f'Ожидали "{category_name}" в названии категории, но получили "{name}"'

    @allure.step('Проверка названия тега {tag_name} в заголовке на странице тега')
    def check_tag_name(self, tag_name):
        name = self.get_feed_section_name(timeout=10)
        tag_name, name = tag_name.lower(), name.lower()
        assert tag_name in name, f'Ожидали "{tag_name}" в названии категории, но получили "{name}"'

    @allure.step('Проверка наличия в блоке ожидаемого числа игр')
    def check_block_has_correct_number_of_games(self, num_of_block, expected_num_of_games):
        if self.driver.is_mobile:
            locator_to_modify = CataloguePageLocators.FEED_GROUP_NUMBERED_MOBILE
        else:
            locator_to_modify = CataloguePageLocators.FEED_GROUP_NUMBERED
        locator = insert_data_into_locator(locator_to_modify, num_of_block)
        locator = (locator[0], locator[1] + '//li[not(contains(@data-testid, "feed-grid-tile"))]')
        num_of_games = len(self.driver.find_elements(*locator))
        assert (
            num_of_games == expected_num_of_games
        ), f'В блоке ожидается {expected_num_of_games} игр, в получили {num_of_games}'

    @allure.step('Получение списка карточек игр в поиске')
    def get_search_feed_cards(self, fast=False):
        if not fast:
            self.get_visible_element(SearchResultsPageLocators.SEARCH_RESULTS, 10)
            self.scroll_to_see(FooterLocators.FOOTER, retries=10)
        self.get_visible_element(SearchResultsPageLocators.SEARCH_RESULTS)
        feed = self.get_visible_element(CataloguePageLocators.FEED)
        result_items = feed.find_elements(*CataloguePageLocators.GAME_CARD)
        return result_items

    @allure.step('Получение результатов поиска')
    def get_search_feed_results(self):
        search_feed_elements = self.get_search_feed_cards(fast=True)
        return [
            self.get_present_element(CataloguePageLocators.GAME_CARD_TITLE, parent_element=element).get_attribute(
                'textContent'
            )
            for element in search_feed_elements
        ]

    @allure.step('Получение списка названий рекомендованных игр')
    def get_recomended_game_titles(self):
        game_titles = self.get_visible_elements(CataloguePageLocators.GAME_CARD_RECOMENDED_TITLE)
        return [title.text for title in game_titles]

    @allure.step('Нажатие на карточку рекомендованной игры')
    def click_recomended_game(self):
        game_card_locator = (
            CataloguePageLocators.GAME_CARD_RECOMENDED_MOBILE
            if self.driver.is_mobile
            else CataloguePageLocators.GAME_CARD_RECOMENDED
        )
        self.find_element_and_click(game_card_locator)

    @allure.step('Получение названия игры из списка "Мои игры"')
    def get_your_game_title(self):
        game_cards = self.driver.find_elements(*CataloguePageLocators.YOUR_GAME_CARD)
        return game_cards[0].text

    @allure.step('Получение секции "Мои игры"')
    def get_your_games_feed(self):
        return self.get_visible_element(CataloguePageLocators.PLAYED_FEED)

    @allure.step('Получение заголовка "Мои игры"')
    def get_your_games_header(self):
        return self.get_visible_element(CataloguePageLocators.PLAYED_GAME_HEADER)

    @allure.step('Получение названий игр из списка "Мои игры"')
    def get_your_game_titles(self, profile_page=False):
        locator = ProfilePageLocators.GAME_CARD if profile_page else CataloguePageLocators.YOUR_GAME_CARD
        game_titles = self.get_visible_elements(locator)
        return [title.text for title in game_titles]

    @allure.step('Получение ссылок игр из списка "Мои игры"')
    def get_your_game_urls(self, profile_page=False):
        locator = ProfilePageLocators.MY_GAME_CARD_HREF if profile_page else CataloguePageLocators.YOUR_GAME_CARD_HREF
        game_urls = self.get_visible_elements(locator)
        links = [elem.get_attribute('href') for elem in game_urls]
        return links

    @allure.step('Клик по карточке игры в разделе "Промо" и получение названия игры')
    def click_promo_card_and_get_title(self, lang: str) -> str:
        # Параметр lang не пробрасывается в игру при открытии из каталога, из-за чего может открыться неверный перевод
        force_lang_cookie = set_force_lang_cookie(self.driver, lang=lang)
        with allure.step('Клик по карточке промоакции'):
            self.element_clickable(CataloguePageLocators.PROMO_CARD).click()
            self.switch_to_window(1)  # переключаем фокус на страницу с игрой
        with allure.step('Инициализация страницы игры'):
            if self.driver.is_mobile:
                self.driver.refresh()
            game_page = GamePage(self.driver)
        with allure.step('Получаем название игры'):
            if self.driver.is_mobile or not is_kubr_domain(self.driver):
                game_page.guard_dialogue = GamePlayPopup(self.driver)
                game_title = game_page.guard_dialogue.get_game_title_text().replace('Игра', '').strip()
            else:
                game_title = game_page.get_visible_element(GamePageLocators.HEADER_GAME_TITLE).text
        remove_force_lang_cookie(self.driver, force_lang_cookie)
        game_page.close_guard_dialogue()
        wait_game_added_to_my_games(self.driver)
        return game_title

    @allure.step('Сравнение ожидаемого URL игры {url_expected} с актуальным {url_actual}')
    def clean_compare(self, url_actual, url_expected):
        def splitter(url):
            if '?' in url:
                return url.split('?')[0]
            return url

        return splitter(url_actual) == splitter(url_expected)

    @allure.step('Получение списка описаний категории')
    def find_all_category_description_text(self):
        description_element_list = self.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION_TEXT)
        return [description.text for description in description_element_list]

    @allure.step('Проверка открытия игры по элементу с ссылкой')
    def check_game_link_can_open_by_web_element(self, game_link_element: WebElement):
        check_game_link_can_open_by_web_element(self.driver, game_link_element)

    @allure.step('Получение ссылок страниц пагинации в категории')
    def get_seo_page_urls(self):
        game_urls = self.get_visible_elements(CataloguePageLocators.SEO_PAGINATION_HREF)
        links = [elem.get_attribute('href') for elem in game_urls]
        return links

    @allure.step('Проверяем значение href у ссылки')
    def check_link_href(self, expected_url, locator):
        href = self.get_present_element(locator).get_attribute('href')
        assert expected_url == href, f'Ожидаемый url - {expected_url}, не совпал с полученным - {href}'

    @allure.step('Получение иконки и названия текущей категории из сайдбара')
    def get_active_category_elements_from_sidebar(self):
        self.expand_all_categories_and_tags()
        icon = self.get_present_element(LeftMenuPageLocators.CATEGORY_ACTIVE_ICON)
        icon_classes = icon.get_attribute('class').split(' ')
        icon_name = [class_ for class_ in icon_classes if 'Icon_type_category' in class_][0]
        title = self.get_present_element(LeftMenuPageLocators.CATEGORY_ACTIVE).text
        return icon_name, unicodedata.normalize('NFKD', title)

    @allure.step('Получение названия текущего тега из сайдбара')
    def get_active_tag_title_from_sidebar(self):
        self.expand_all_categories_and_tags()
        if self.driver.is_mobile:
            time.sleep(0.2)  # Ожидание для прогрузки сайдбара на мобилках
        title = self.get_present_element(LeftMenuPageLocators.TAG_ACTIVE).text
        return unicodedata.normalize('NFKC', title.lower())

    @allure.step('Проверка цвета подложки при ховере на элемент')
    def check_hover_background(self, element, expected_rgb):
        """
        Проверяет, что при ховере на указанный элемент появляется подложка нужного цвета.
        :param element: Web элемент, на который нужно навести курсор
        :param expected_rgb: Ожидаемый цвет фона в формате RGB (например, 'rgb(128, 128, 128)'
        """

        with allure.step('Ховер на элемент'):
            self.hover_element(element)
        with allure.step(f'Проверка, что при ховере на элемент {element} появилась подложка'):
            current_color = element.value_of_css_property('background-color')
            assert (
                expected_rgb in current_color
            ), f'Проверить руками, что при ховере на элемент {element} появляется подложка с цветом {expected_rgb}, текущее значение: {current_color}!'

    @allure.step('Проверка url страницы "Будьте в плюсе"')
    def check_url_plus(self):
        self.switch_to_window(-1)
        self.wait_string_in_url('https://plus.yandex.ru/')
        self.wait_string_in_url('clientSource=games')
        self.driver.close()

    @allure.step('Получение списка элементов в блоке перелинковки')
    def get_inter_links_elements_list(self) -> list[WebElement]:
        elements_list = self.get_visible_elements(CataloguePageLocators.SEO_INTER_LINK_CARD)
        assert elements_list, 'Список ссылок перелинковки не должен быть пустой!'
        return elements_list

    @allure.step('Проверка микса категорий и тегов в блоке перелинковки и их иконок')
    def check_inter_links_content(self, elements_list: list[WebElement]):
        """
        Метод перебирает элементы в блоке перелинковки (SEO) и проверяет, что среди них есть карточки категории
        и карточки тегов (в блоке должен быть микс из этих разделов) с соответствующими иконками.
        Производится проверка ссылки для определения типа раздела и проверка наличия иконки раздела.
        """
        counter_cat, counter_tag = 0, 0

        for element in elements_list:
            href = element.get_attribute('href')
            if f'/{self.driver.service_config.paths.category}/' in href:
                self.get_visible_element(
                    CataloguePageLocators.SEO_INTER_LINK_CARD_ICON_CATEGORY, parent_element=element
                )
                counter_cat += 1
            elif f'/{self.driver.service_config.paths.tag}/' in href:
                self.get_visible_element(CataloguePageLocators.SEO_INTER_LINK_CARD_ICON_TAG, parent_element=element)
                counter_tag += 1
        assert (
            counter_cat > 0 and counter_tag > 0
        ), f'В списке блока перелинковки должны быть и категории, и теги! Получили категорий: {counter_cat}; тегов: {counter_tag}'

    @allure.step('Получение списка названий разделов из блока перелинковки')
    def get_inter_links_titles(self, elements_list: list[WebElement]) -> list[str]:
        titles_list = []
        for element in elements_list:
            titles_list.append(element.get_attribute('title'))
        assert '' not in titles_list, 'В списке ссылок перелинковки не должно быть пустых title!'
        return titles_list

    @allure.step('Поиск карточки игры по названию игры')
    def get_game_card_by_title(self, game_title: str) -> WebElement:
        game_card_locator = insert_data_into_locator(CataloguePageLocators.GAME_CARD_BY_TITLE, game_title)
        return self.get_visible_element(game_card_locator)

    @allure.step('Проверка, что в URL отсутствует параметр "lang="')
    def check_url_without_lang_param(self, expected_url):
        current_url = self.driver.current_url
        assert 'lang=' not in current_url, f'В URL обнаружен нежелательный параметр "lang=": {current_url}'
        assert expected_url == current_url, f'Ожидаемый url - {expected_url}, не совпал с полученным - {current_url}'

    @allure.step('Получение и проверка соответствия пар альтернативных ссылок-языков страницы сайта ожидаемым')
    def check_alternate_hrefs(self, expected_urls: dict, path: str, lang_values: dict):
        expected_langs = (
            DEFAULT_LANGS_WITH_RTL if self.driver.is_int_service else DEFAULT_LANGS_WITH_RTL + list(KUBR_LANG)
        )

        alternate_url_lang_pairs = self.get_alternate_url_lang_pairs()
        assert len(expected_urls) == len(alternate_url_lang_pairs), error_with_attach(
            'Размер списков ожидаемых и фактических пар альтернативных ссылок-языков различается!',
            expected_urls,
            alternate_url_lang_pairs,
        )

        # Далее проверка только ограниченного списка основных языков в угоду поддерживаемости
        mismatches = []
        for key in expected_urls:
            if key in expected_langs:
                expected_urls[key] = f'{expected_urls[key].rstrip("/")}/{path}/{lang_values[key]}'
                if expected_urls[key] != alternate_url_lang_pairs[key]:
                    mismatches.append({'expected': expected_urls[key], 'actual': alternate_url_lang_pairs[key]})
        assert not mismatches, error_with_attach(
            'Ожидаемые и фактические пары альтернативных ссылок-языков не соответствуют!', mismatches
        )

    @allure.step('Проверка атрибутов description и title')
    def soft_check_seo_components_main_page(self, soft_assert: SoftAsserts, lang):
        expected_description_text, expected_title_text = (
            MANIFEST_DATA[self.driver.games_service][lang]['description'],
            SEO_MAIN_PAGE_TITLE[self.driver.games_service][lang],
        )

        actual_description_text = self.get_present_element(CataloguePageLocators.SEO_META_DESCRIPTION).get_attribute(
            'content'
        )
        actual_title_text = self.get_present_element(CataloguePageLocators.SEO_TITLE).get_attribute('textContent')

        soft_assert.assert_true(
            expected_description_text == actual_description_text, 'Поле Description не совпало с ожидаемым'
        )
        soft_assert.assert_true(expected_title_text == actual_title_text, 'Поле Title не совпало с ожидаемым')

    @allure.step('Получение зеленого рейтинга карточки игры')
    def get_game_card_rating_high(self):
        return self.get_visible_element(CataloguePageLocators.GAME_CARD_QUALITY_VALUE_HIGH_BADGE)

    @allure.step('Получение серого рейтинга карточки игры')
    def get_game_card_rating_low(self):
        locator = (
            CataloguePageLocators.GAME_CARD_QUALITY_VALUE_LOW_BADGE_MOBILE
            if self.driver.is_mobile
            else CataloguePageLocators.GAME_CARD_QUALITY_VALUE_LOW_BADGE
        )
        return self.get_visible_element(locator)

    @allure.step('Открытие попапа баланса')
    def open_balance_popup(self):
        self.driver.execute_script("window.scrollTo(0, 0)")
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)
        try:
            self.find_element_and_click(ExternalElementsLocators.PORTAL_CURRENCY, timeout=10)
        except ElementClickInterceptedException:
            self.find_element_and_click(ExternalElementsLocators.PORTAL_CURRENCY)
        return BalancePopupElement(self.driver)

    @allure.step('Поиск карточки игры в каталоге по ID {game_id}')
    def get_game_card_by_id(self, game_id: int) -> WebElement:
        game_card_locator = insert_data_into_locator(CataloguePageLocators.GAME_CARD_BY_APP_ID, game_id)
        return self.get_visible_element(game_card_locator)

    @allure.step('Проверка переводов основных элементов в каталоге на {expected_lang}')
    def soft_check_main_elements_translation(self, soft_assert: SoftAsserts, expected_lang: str):
        left_menu_categories_header_text = self.get_left_menu_categories_header_text()
        search_input_placeholder = self.get_visible_element(CataloguePageLocators.SEARCH_INPUT).get_attribute(
            'placeholder'
        )
        recommended_feed_header_text = self.get_visible_element(
            CataloguePageLocators.FEED_RECOMMENDED_SECTION_NAME
        ).text

        soft_assert.assert_true(
            left_menu_categories_header_text == LEFT_MENU_CATEGORIES_HEADER_TEXT[expected_lang],
            f'Ожидали текст кнопки "все категории" {LEFT_MENU_CATEGORIES_HEADER_TEXT[expected_lang]}, '
            f'получили {left_menu_categories_header_text}',
        )
        soft_assert.assert_true(
            search_input_placeholder == SEARCH_INPUT_PLACEHOLDER_TEXT[self.driver.games_service][expected_lang],
            f'Ожидали текст поиска {SEARCH_INPUT_PLACEHOLDER_TEXT[self.driver.games_service][expected_lang]}, '
            f'получили {search_input_placeholder}',
        )
        soft_assert.assert_true(
            RECOMMENDED_CATEGORY_NAME[expected_lang] in recommended_feed_header_text,
            f'Ожидали текст заголовка блока рекомендованных игр {RECOMMENDED_CATEGORY_NAME[expected_lang]}, '
            f'получили {recommended_feed_header_text}',
        )
        if not self.driver.is_mobile:
            login_button_text = self.get_visible_element(MainPageLocators.LOGIN_BUTTON).text
            soft_assert.assert_true(
                login_button_text == LOGIN_LINK_TEXT[expected_lang],
                f'Ожидали текст кнопки логина {LOGIN_LINK_TEXT[expected_lang]}, получили {login_button_text}',
            )

    @allure.step('Нажатие на любую игру из блока "Мои игры" в стики-шапке')
    def click_game_in_sticky_header(self):
        self.find_element_and_click(CataloguePageLocators.HEADER_GAME_CARD)

    @allure.step('Нажатие на кнопку "Мои игры" в стики-шапке')
    def click_my_games_button_in_sticky_header(self):
        self.find_element_and_click(CataloguePageLocators.MY_GAMES_BUTTON)


class GamesCataloguePage(CommonCataloguePage):
    """Catalogue page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)
        locator = (
            CataloguePageLocators.TOUCH_MAIN_SECTION if driver.is_mobile else CataloguePageLocators.DESKTOP_MAIN_SECTION
        )
        assert self.is_element_present(locator, timeout=10), f'Не нашли элемент с локатором {locator}'

    @allure.step('Проверка элементов сайдбара')
    def soft_details_check_sidebar(self, lang, soft_assert: SoftAsserts):
        """Метод, для проверки сайдбара игр софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        if lang == 'ru':
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.PROMOS_CATEGORY, 5),
                f'Не нашли "Скидки и акции" в сайдбаре с локатором {LeftMenuPageLocators.PROMOS_CATEGORY}',
            )
            soft_assert.assert_true(
                self.is_element_present(LeftMenuPageLocators.RECOMENDATION_RULES, 5),
                f'Не нашли кнопку "Правила рекомендаций" в сайдбаре с локатором {LeftMenuPageLocators.RECOMENDATION_RULES}',
            )
        self.soft_details_check_sidebar_common(lang, soft_assert)
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.DEVELOPERS, 5),
            f'Не нашли кнопку "Разработчика игр" в сайдбаре с локатором {LeftMenuPageLocators.DEVELOPERS}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.HELP_LINK, 5),
            f'Не нашли кнопку "Помощь" в сайдбаре с локатором {LeftMenuPageLocators.HELP_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(LeftMenuPageLocators.TERMS_OF_USE, 5),
            f'Не нашли кнопку "Пользовательское соглашение" в сайдбаре с локатором {LeftMenuPageLocators.TERMS_OF_USE}',
        )

    @allure.step('Получение имени пользователя из меню паспорта')
    def get_logged_in_username(self):
        """Checks if user is logged in by username in Passport control"""
        self.element_clickable(MainPageLocators.USER_PASSPORT_CONTROL).click()
        passport_menu = PassportPopup(self.driver)
        passport_name = passport_menu.get_username()
        passport_menu.close_passport_popup()
        return passport_name

    @allure.step('Выход из аккаунта пользователя из меню паспорта')
    def logout_user(self, distrib=False):
        """Passport logout from page header"""
        tabs = self.get_current_windows()
        passport_element = self.element_clickable(MainPageLocators.USER_PASSPORT_CONTROL)
        passport_element.click()
        self.get_visible_element(PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL)
        self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK).click()
        try:
            if self.new_window_opened(tabs):
                self.go_to_new_window(tabs)
            self.element_clickable(PassportPagesLocators.PASSPORT_ACCOUNT_LIST_DOTS).click()
            self.element_clickable(PassportPagesLocators.PASSPORT_ACCOUNT_EXIT).click()
            os.environ['GAMES_AUTH_SID'] = ''
            os.environ['GAMES_AUTH_SID2'] = ''
            os.environ['GAMES_AUTH_YID'] = ''
            while (
                'https://passport.yandex.ru/auth/' in self.driver.current_url
                or 'https://passport-test.yandex.ru/auth/' in self.driver.current_url
            ):
                self.driver.close()
                self.switch_to_window(0)
            self.wait_element_disappear(MainPageLocators.USER_PASSPORT_CONTROL)
            self.driver.refresh()
        except (TimeoutException, AttributeError, NoSuchWindowException):
            self.switch_to_window(0)
            pass
        if not distrib:
            self.get_visible_element(MainPageLocators.LOGIN_BUTTON)
            self.element_invisible(MainPageLocators.USER_PASSPORT_CONTROL, 3)

    @allure.step('Удаление игры из списка "Мои игры" без подтверждения')
    def delete_your_game_without_confirm(self, lang):
        block_change_locator = insert_data_into_locator(
            CataloguePageLocators.YOUR_GAME_CHANGE_AND_DONE_BUTTON_PER_LANG, CHANGE_BUTTON_TEXTS[lang]
        )
        self.find_element_and_click(block_change_locator)
        self.click_through(self.get_visible_element(CataloguePageLocators.YOUR_GAME_DELETE_BUTTON))

    @allure.step('Авторизация на платформе дистрибуции')
    def login_on_distribution_site(self, lang='ru'):
        with allure.step('Клик по кнопке авторизации и переход в открытую вкладку'):
            self.element_clickable(MainPageLocators.LOGIN_BUTTON).click()
            self.switch_to_window(-1)
        with allure.step('Авторизация'):
            login_user_full(self.driver, lang=lang, distrib=True)
            self.number_of_windows_to_be(1)
        with allure.step('Переключение на фрейм каталога и проверка, что не отображается кнопка "Войти"'):
            self.switch_to_frame(ExternalElementsLocators.DISTRIBUTION_FRAME)
            CataloguePage(self.driver)

    @allure.step('Выход из аккаунта на платформе дистрибуции')
    def logout_on_distribution_site(self):
        with allure.step('Клик на кнопку "Выйти" в попапе'):
            self.element_clickable(MainPageLocators.USER_PASSPORT_CONTROL).click()
            self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK).click()
        with allure.step('Проверка, что окно разлогина закрывается и переключение на первую вкладку'):
            self.number_of_windows_to_be(1)
            self.switch_to_window(0)
        with allure.step('Переключение на фрейм каталога'):
            self.switch_to_frame(ExternalElementsLocators.DISTRIBUTION_FRAME)

    @allure.step('Открываем рандомные игры из каталога - пытаемся получить окно фидбека')
    @retry((TimeoutException, StaleElementReferenceException), tries=7, delay=2)
    def get_game_feedback_modal_with_retries(self, expected_catalogue_url: str):
        self.driver.get(expected_catalogue_url)
        self.scroll_screens(screens=1, timeout=4)
        self.open_random_game()
        self.switch_to_window(-1)
        game_page = GamePage(self.driver)
        game_page.click_through(game_page.game_frame)
        time.sleep(2)  # ожиданием и кликами эмулируем игру
        self.driver.close()
        self.switch_to_window(0)
        self.get_visible_element(CataloguePageLocators.FEEDBACK_MODAL, 15)

    @allure.step('Готовим блок фидбека для сравнения скриншотами: удаляем уникальные аватар и название игры')
    def prepare_feedback_modal_for_screenshot(self):
        logo = self.get_visible_element(CataloguePageLocators.FEEDBACK_MODAL_IMAGE)
        self.driver.execute_script("""arguments[0].setAttribute('hidden','"true"')""", logo)
        title = self.get_visible_element(CataloguePageLocators.FEEDBACK_MODAL_TITLE)
        self.driver.execute_script('arguments[0].remove();', title)


class PlayhopCataloguePage(CommonCataloguePage):
    """Catalogue page action methods come here"""

    def __init__(self, driver, *args, **kwargs):
        super().__init__(driver)
        locator = (
            CataloguePageLocators.TOUCH_MAIN_SECTION if driver.is_mobile else CataloguePageLocators.DESKTOP_MAIN_SECTION
        )
        assert self.is_element_present(locator, timeout=10), f'Не нашли элемент с локатором {locator}'

    @allure.step('Проверка элементов сайдбара')
    def soft_details_check_sidebar(self, lang, soft_assert: SoftAsserts):
        """Метод, для проверки сайдбара игр софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        self.soft_details_check_sidebar_common(lang, soft_assert)
        if self.driver.games_service in MAIN_SERVICES:
            soft_assert.assert_true(
                self.is_element_present(PlayhopLeftMenuPageLocators.DEVELOPERS, 5),
                f'Не нашли кнопку "Developers" в сайдбаре с локатором {PlayhopLeftMenuPageLocators.DEVELOPERS}',
            )
        soft_assert.assert_true(
            self.is_element_present(PlayhopLeftMenuPageLocators.HELP_LINK, 5),
            f'Не нашли кнопку "Help" в сайдбаре с локатором {PlayhopLeftMenuPageLocators.HELP_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopLeftMenuPageLocators.TERMS_OF_USE, 5),
            f'Не нашли кнопку "User agreement" в сайдбаре с локатором {PlayhopLeftMenuPageLocators.TERMS_OF_USE}',
        )

    @allure.step('Ожидание загрузки баланса')
    def wait_balance_loaded(self):
        if self.driver.games_service in DISTRIB_SERVICES:
            # если используем метод вместо ожидания загрузки каталога, в дистриб сервисах нет баланса
            self.wait_for_complete_page_load()
        else:
            super().wait_balance_loaded()

    @allure.step('Получение имени пользователя из меню паспорта')
    def get_logged_in_username(self):
        """Checks if user is logged in by username in Passport control"""
        self.element_clickable(MainPageLocators.USER_PASSPORT_CONTROL).click()
        passport_menu = PassportPopup(self.driver)
        passport_name = passport_menu.get_username()
        passport_menu.close_passport_popup()
        return passport_name

    @allure.step('Выход из аккаунта пользователя из меню паспорта')
    def logout_user(self):
        """Passport logout from page header"""
        html_element = self.get_visible_element(MainPageLocators.HTML_ELEMENT)
        self.element_clickable(PlayhopMainPageLocators.USER_ACCOUNT).click()
        self.element_clickable(PlayhopPassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK).click()
        self.wait_for_staleness(html_element)  # Ждем, что страница перезагрузилась
        self.wait_for_complete_page_load()

        self.get_visible_element(PlayhopMainPageLocators.LOGIN_BUTTON)

    @allure.step('Удаление игры из списка "Мои игры" без подтверждения')
    def delete_your_game_without_confirm(self, lang):
        block_change_locator = insert_data_into_locator(
            PlayhopCataloguePageLocators.YOUR_GAME_CHANGE_AND_DONE_BUTTON_PER_LANG, CHANGE_BUTTON_TEXTS[lang]
        )
        self.find_element_and_click(block_change_locator)
        self.click_through(self.get_visible_element(PlayhopCataloguePageLocators.YOUR_GAME_DELETE_BUTTON))
