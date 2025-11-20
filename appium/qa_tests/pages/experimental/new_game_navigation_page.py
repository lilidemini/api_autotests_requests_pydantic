import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.webdriver import ActionChains

from data.services_config_data import ServiceNames
from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import NewGameNavigationElements, GamePageElements
from locators.left_menu_page_locators import LeftMenuPageLocators
from locators.main_page_locators import MainPageLocators
from locators.promocodes_locators import PromocodesLocators
from locators.sticky_banner_locators import StickyBannerLocators
from pages.game_pages import CommonGamePage


class NewGameNavigationPage(CommonGamePage):

    def __init__(self, driver):
        super().__init__(driver)

        self.game_frame = self.get_present_element(GamePageElements.GAME_FRAME)

        self.service_button_locator = MainPageLocators.HEADER_GENERAL_LOGO

    @allure.step('Проверка основных блоков в новой навигации на странице игры')
    def soft_check_new_navigation_blocks(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(NewGameNavigationElements.CONTAINER_HEADER),
            'Нет шапки страницы в новой навигации страницы игры!',
        )
        soft_assert.assert_true(
            self.is_element_present(NewGameNavigationElements.CONTAINER_SIDEBAR),
            'Нет сайдбара в новой навигации страницы игры!',
        )
        soft_assert.assert_true(
            self.is_element_present(NewGameNavigationElements.CONTAINER_GAME_WINDOW),
            'Нет страницы с игрой в новой навигации страницы игры!',
        )
        soft_assert.assert_true(
            self.is_element_present(NewGameNavigationElements.CONTAINER_STICKY_BLOCK),
            'Нет блока стики в новой навигации страницы игры!',
        )

    @allure.step('Проверка элементов шапки в новой навигации на странице игры')
    def soft_check_new_navigation_header(self, soft_assert: SoftAsserts, is_middle_layer: bool):
        container = self.get_visible_element(NewGameNavigationElements.CONTAINER_HEADER)

        elements_visible = [
            (MainPageLocators.HEADER_GENERAL_LOGO, 'Не отображается лого сервиса в шапке новой навигации!'),
            (NewGameNavigationElements.HEADER_BALANCE, 'Не отображается баланс в шапке новой навигации страницы игры!'),
            (NewGameNavigationElements.HEADER_MENU_BTN, 'Кнопка меню отсутствует в шапке новой навигации!'),
            (NewGameNavigationElements.HEADER_FULLSCREEN_BTN, 'Кнопка фулскрина отсутствует в шапке новой навигации!'),
            (NewGameNavigationElements.HEADER_GAME_TITLE, 'Кнопка тайтла отсутствует в шапке новой навигации!'),
        ]
        elements_not_present = []

        if is_middle_layer:
            elements_visible.append(
                (NewGameNavigationElements.MIDDLE_LAYER_AUTH_BUTTON, 'Кнопка авторизации отсутствует в среднем слое!'),
            )
        else:
            elements_not_present.append(
                (NewGameNavigationElements.MIDDLE_LAYER_AUTH_BUTTON, 'Кнопка авторизации присутствует в среднем слое!')
            )

        for locator, error_msg in elements_visible:
            soft_assert.assert_true(self.is_element_visible(locator, parent_element=container), error_msg)
        for locator, error_msg in elements_not_present:
            soft_assert.assert_false(self.is_element_present(locator, timeout=1), error_msg)

    @allure.step('Проверка элементов блока стики в новой навигации на странице игры')
    def soft_check_new_navigation_sticky_block(self, soft_assert: SoftAsserts):
        container = self.get_visible_element(NewGameNavigationElements.CONTAINER_STICKY_BLOCK)
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.HEADER_DISABLE_ADV_BUTTON, parent_element=container),
            'Не отображается кнопка отключения рекламы в новой навигации страницы игры!',
        )
        soft_assert.assert_true(
            self.is_element_visible(StickyBannerLocators.STICKY_BANNER_YANDEX, parent_element=container),
            'Не отображается стики реклама в новой навигации страницы игры!',
        )

    @allure.step('Проверка элементов сайдбара в новой навигации на странице игры')
    def soft_check_new_navigation_sidebar(self, soft_assert: SoftAsserts):
        container = self.get_visible_element(NewGameNavigationElements.CONTAINER_SIDEBAR)

        if not self.driver.is_int_service:
            soft_assert.assert_true(
                self.is_element_visible(LeftMenuPageLocators.PROMOS_CATEGORY, parent_element=container),
                'Не отображается раздел "Скидки и акции" в сайдбаре новой навигации для КУБР доменов!',
            )
        soft_assert.assert_true(
            len(self.get_present_elements(LeftMenuPageLocators.CATEGORY_ITEM, parent_element=container)) >= 30,
            'Нет категорий в сайдбаре новой навигации страницы игры! (Ожидалось 30+, включая промо)',
        )
        soft_assert.assert_true(
            len(self.get_visible_elements(LeftMenuPageLocators.CATEGORY_ICON, parent_element=container)) > 0,
            'Иконки в сайдбаре новой навигации должны быть видимы!',
        )
        soft_assert.assert_true(
            not self.are_elements_visible(
                LeftMenuPageLocators.CATEGORY_ITEM_TITLE, parent_element=container, timeout=1
            ),
            'Названия категорий в сайдбаре новой навигации страницы игры должны быть скрыты!',
        )

    @allure.step('Навести курсор на сайдбар в новой навигации')
    def new_navigation_hover_sidebar(self):
        sidebar = self.get_visible_element(NewGameNavigationElements.CONTAINER_SIDEBAR)
        self.hover_element(sidebar)
        self.get_visible_elements(LeftMenuPageLocators.CATEGORY_ITEM_TITLE, parent_element=sidebar)

    @allure.step('Проверка сайдбара в новой навигации')
    def new_navigation_check_sidebar(self):
        sidebar = self.get_visible_element(NewGameNavigationElements.CONTAINER_SIDEBAR)
        category_titles = self.get_present_elements(LeftMenuPageLocators.CATEGORY_ITEM_TITLE, parent_element=sidebar)
        category_blocks = self.get_present_elements(
            NewGameNavigationElements.SIDEBAR_CATEGORY_ITEM_BLOCK, parent_element=sidebar
        )
        assert len(category_blocks) > 0, 'Число категорий должно быть ненулевым!'
        assert all(list(map(lambda x: x.text, category_titles))), 'Названия категорий не должны быть пустыми!'

        first_category = category_blocks[0]
        bg_before = first_category.value_of_css_property('background-color')
        self.hover_element(first_category)
        bg_after = self.get_visible_element(
            NewGameNavigationElements.SIDEBAR_CATEGORY_ITEM_BLOCK, parent_element=sidebar
        ).value_of_css_property('background-color')
        assert bg_before != bg_after, 'При ховере по категории в сайдбаре не появилась подсветка элемента!'

    @allure.step('Открытие категории "Новые" из сайдбара в новой навигации страницы игры')
    def new_navigation_sidebar_open_new_category(self):
        self.find_element_and_click(LeftMenuPageLocators.NEW_CATEGORY)
        self.number_of_windows_to_be(2)
        self.switch_to_window(-1)
        self.wait_string_in_url('new')

    @allure.step('Проверка отсутствия сайдбара')
    def new_navigation_check_no_sidebar(self):
        self.wait_element_not_to_appear(NewGameNavigationElements.CONTAINER_SIDEBAR)

    @allure.step('Проверка отсутствия футера')
    def new_navigation_check_no_footer(self):
        self.wait_element_not_to_appear(NewGameNavigationElements.CONTAINER_FOOTER)

    def get_clickable_search_input(self):
        self.wait_for_complete_page_load()
        return self.element_clickable(CataloguePageLocators.SEARCH_INPUT, timeout=6)

    @allure.step('Проверка ввода в поле поиска в шапке')
    def check_search_input(self):
        text = 'some search text'
        search_input = self.get_clickable_search_input()
        search_input.send_keys(text)
        assert search_input.get_attribute('value') == text, 'Поле ввода поиска не содержит ожидаемый текст'

    @allure.step('Очистка поля поискового ввода кликом по крестику')
    def clear_search_input(self):
        search_input = self.get_clickable_search_input()
        self.find_element_and_click(CataloguePageLocators.CROSS_BUTTON)
        assert not search_input.get_attribute('value'), 'Поле ввода поиска не было очищено'

    @allure.step('Поиск игры по тексту {text}')
    def search_games(self, text):
        search_input = self.get_clickable_search_input()
        search_input.send_keys(text)
        self.click_retry(CataloguePageLocators.SEARCH_BUTTON)

    def get_controls_popup(self):
        return self.get_visible_element(NewGameNavigationElements.CONTROL_PANEL_POPUP)

    @allure.step('Проверка ключевых элементов меню в игре')
    def soft_check_elements_on_game_menu_popup(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.MENU_HOW_TO_PLAY),
            f'Не нашли кнопку "Как играть" с локатором {NewGameNavigationElements.MENU_HOW_TO_PLAY}',
        )
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.MENU_ADD_SHORTCUT, 5),
            f'Не нашли кнопку "Добавить на рабочий стол" с локатором {NewGameNavigationElements.MENU_ADD_SHORTCUT}',
        )
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.MENU_DISABLE_AD),
            f'Не нашли кнопку "Отключить рекламу" с локатором {NewGameNavigationElements.MENU_DISABLE_AD}',
        )
        soft_assert.assert_true(
            self.is_element_visible(PromocodesLocators.PROMOCODES_ENTRY_POINT_GAME_PAGE),
            f'Не нашли кнопку "Активировать код" с локатором {PromocodesLocators.PROMOCODES_ENTRY_POINT_GAME_PAGE}',
        )
        if not self.driver.is_int_service:
            soft_assert.assert_true(
                self.is_element_visible(NewGameNavigationElements.MENU_RATE_GAME),
                f'Не нашли кнопку "Оценить игру" с локатором {NewGameNavigationElements.MENU_RATE_GAME}',
            )
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.MENU_SHARE_GAME),
            f'Не нашли кнопку "Поделиться" с локатором {NewGameNavigationElements.MENU_SHARE_GAME}',
        )
        soft_assert.assert_true(
            self.is_element_visible(NewGameNavigationElements.MENU_CLAIM),
            f'Не нашли кнопку "Сообщить о проблеме" с локатором {NewGameNavigationElements.MENU_CLAIM}',
        )

    @allure.step('Нажатие на кнопку меню')
    def click_menu_button(self):
        btn = self.element_clickable(NewGameNavigationElements.HEADER_MENU_BTN)
        return ActionChains(self.driver).move_to_element(btn).click().perform()

    @allure.step('Нажимаем на кнопку фуллскрина')
    def click_fullscreen_button(self):
        self.find_element_and_click(NewGameNavigationElements.HEADER_FULLSCREEN_BTN)

    def get_menu_container(self):
        return self.get_visible_element(NewGameNavigationElements.GAME_MENU_REACT)

    @allure.step('Нажимаем кнопку "Все игры" на среднем слое')
    def click_all_games_btn(self):
        self.find_element_and_click(NewGameNavigationElements.ALL_GAMES_BTN)

    @allure.step('Проверка основных элементов среднего слоя в новой навигации')
    def soft_check_middle_layer(self, soft_assert: SoftAsserts):
        elements_visible = [
            (NewGameNavigationElements.MIDDLE_LAYER_GAME_TITLE, 'Не отображается название игры в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_SHORT_DESC, 'Не отображается короткое описание в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_RATINGS_CONTAINER, 'Не отображаются рейтинги игры в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_PUBLISHER, 'Не отображается имя разработчика в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_AGE_RATING, 'Не отображается возрастной рейтинг в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_BACK_BUTTON, 'Не отображается кнопка "все игры" в среднем слое!'),
            (NewGameNavigationElements.MIDDLE_LAYER_SIMILAR_GAMES_BLOCK, 'Не отображается блок похожих!'),
            (NewGameNavigationElements.MIDDLE_LAYER_SIMILAR_GAMES_HEADER, 'Не отображается заголовок похожих!'),
            (NewGameNavigationElements.MIDDLE_LAYER_FOOTER_LINKS_ITEM, 'Не отображаются legal-ссылки в среднем слое!'),
        ]

        if self.driver.games_service == ServiceNames.YANDEX:
            elements_visible.append(
                (NewGameNavigationElements.MIDDLE_LAYER_FOOTER_COPYRIGHT, 'Не отображается копирайт в среднем слое!')
            )

        for element, err_msg in elements_visible:
            soft_assert.assert_true(self.is_element_visible(element), err_msg)

    @allure.step('Получить ссылку из лого в шапке страницы')
    def get_href_from_header_logo(self) -> str:
        return self.get_visible_element(NewGameNavigationElements.HEADER_LOGO_LINK).get_attribute('href')

    @allure.step('Открываем окно информации об игре из шапки')
    def open_info_from_header(self):
        self.element_clickable(NewGameNavigationElements.HEADER_GAME_TITLE, timeout=10).click()
