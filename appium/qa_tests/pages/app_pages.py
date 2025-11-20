import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common.exceptions import TimeoutException

from locators.main_page_locators import MainPageLocators
from utilities.game.rating_helpers import check_rating_color_values, check_age_tag_values
from locators.game_page_locators import (
    SimilarGamesLocators,
    GamePageLocators,
    GamePageElements,
    GamePagePurchaseModalLocators,
)
from data.games import RATING_BLOCK_DATA, SIMILAR_GAMES_TITLE
from locators.app_page_locators import AppPageLocators, PlayhopAppPageLocators
from pages.base_pages import BasePage
from utilities.common.string_methods import assert_text_pairs
from utilities.common.utils import insert_data_into_locator
from utilities.seo.seo_helpers import collect_title_alt_pairs


class AppPage:
    """Factory for GamesAppPage"""

    def __new__(cls, driver):
        return PlayhopAppPage(driver) if getattr(driver, 'is_int_service', False) else GamesAppPage(driver)


class GameInfoPopup(BasePage):

    @allure.step('Проверка ключевых элементов попапа информации об игре')
    def soft_check_elements_on_game_info_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов попапа в игре софт-ассертами."""
        page_elements = [
            (GamePageElements.GAME_PAGE_IMAGE, 'Не нашли аватарку игры с локатором {}'),
            (AppPageLocators.GAME_TITLE, 'Не нашли название игры с локатором {}'),
            (AppPageLocators.DEVELOPER, 'Не нашли название разработчика с локатором {}'),
            (AppPageLocators.DESCRIPTION_SECTION, 'Не нашли секцию с описание игры с локатором {}'),
            (AppPageLocators.FEATURES_SECTION, 'Не нашли секцию "Информация об игре" с локатором {}'),
            (AppPageLocators.AGE_RATING, 'Не нашли возрастной рейтинг с локатором {}'),
            (AppPageLocators.GAME_CATEGORIES, 'Не нашли категории с локатором {}'),
            (AppPageLocators.APP_MODAL_CARD, 'Не нашли медиа контент (скриншоты игры) с локатором {}'),
            (AppPageLocators.SHARE_BUTTON, 'Не нашли кнопку "Поделиться" в блоке "Информация об игре" с локатором {}'),
            (
                AppPageLocators.SUPPORT_BUTTON,
                'Не нашли кнопку "Сообщить о проблеме" в блоке "Информация об игре" с локатором {}',
            ),
            (AppPageLocators.DESCRIPTION_TITLE, 'Не нашли заголовок "Об игре" с локатором {}'),
            (AppPageLocators.FEATURES_TITLE, 'Не нашли заголовок "Информация об игре" с локатором {}'),
            (AppPageLocators.GAME_PAGE_TAG, 'Не нашли теги с локатором {}'),
            (GamePageLocators.GAME_RATING_VALUE, 'Не нашли рейтинг игроков с локатором {}'),
            (SimilarGamesLocators.SIMILAR_GAMES_BLOCK, 'Не нашли блок похожих игр с локатором {}'),
        ]

        page_elements_desktop = [
            (AppPageLocators.GAME_INSTRUCTION_TITLE, 'Не нашли заголовок "Как играть" с локатором {}'),
            (AppPageLocators.GAME_INSTRUCTION_DESCRIPTION, 'Не нашли текст в блоке "Как играть" с локатором {}'),
            (AppPageLocators.GAME_DESCRIPTION, 'Не нашли текст описания игры с локатором {}'),
        ]

        page_elements_mobile = [
            (AppPageLocators.MOBILE_COLLAPSED_DESCRIPTION, 'Не нашли свернутый текст описания игры с локатором {}')
        ]

        if self.driver.is_mobile:
            page_elements += page_elements_mobile
        else:
            page_elements += page_elements_desktop

        for locator, message in page_elements:
            self.soft_check_element_visible(soft_assert, locator, message.format(locator))


class CommonAppPage(GameInfoPopup):
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    @allure.step('Проверка рейтинга и оценок игроков')
    def check_rating_elements(self, lang):
        data = RATING_BLOCK_DATA[self.driver.games_service][lang]
        quality, rating = data['QUALITY'], data['RATING']

        if self.driver.is_mobile:
            quality_value_locator = AppPageLocators.QUALITY_SCORE_VALUE_MOBILE
            quality_text_locator = AppPageLocators.QUALITY_SCORE_TEXT_MOBILE
            rating_value_locator = AppPageLocators.RATING_VALUE_MOBILE
            rating_text_locator = AppPageLocators.RATING_TEXT_MOBILE
        else:
            quality_value_locator = AppPageLocators.QUALITY_SCORE_VALUE
            quality_text_locator = AppPageLocators.QUALITY_SCORE_TEXT
            rating_value_locator = AppPageLocators.RATING_VALUE
            rating_text_locator = AppPageLocators.RATING_TEXT

        quality_value_element = self.get_visible_element(quality_value_locator)
        quality_value_number = int(quality_value_element.text)
        assert quality_value_number in range(101), f'Значение "{quality}" = {quality_value_number}'

        quality_text_element = self.get_visible_element(quality_text_locator)
        quality_text = quality_text_element.text
        assert quality_text == quality, f'Тексты не соответствуют: ожидали "{quality}", получили {quality_text}'

        rating_value_element = self.get_visible_element(rating_value_locator)
        rating_value_number = float(rating_value_element.text.replace(',', '.'))
        assert 0 < rating_value_number <= 5, f'Значение "{rating}" = {rating_value_number}'

        rating_text_element = self.get_visible_element(rating_text_locator)
        rating_text = rating_text_element.text
        assert rating_text == rating, f'Тексты не соответствуют: ожидали "{rating}", получили {rating_text}'

    @allure.step('Проверка цвета рейтинга игры на странице игры')
    def check_rating_color_on_app_page(self, expected_color, color_name):
        locator = (
            AppPageLocators.QUALITY_SCORE_VALUE_MOBILE if self.driver.is_mobile else AppPageLocators.QUALITY_SCORE_VALUE
        )
        rating_color_tag_element = self.get_visible_element(locator)
        check_rating_color_values(rating_color_tag_element, expected_color, color_name)

    @allure.step('Проверка значка с возрастом в окне информации')
    def check_age_in_info(self, expected_age, expected_color, color_name):
        locator = GamePageLocators.AGE_TAG_MOBILE if self.driver.is_mobile else GamePageLocators.AGE_TAG_INFO
        age_tag_element = self.get_visible_element(locator)
        check_age_tag_values(age_tag_element, expected_age, expected_color, color_name)

    def check_display_category_item(self):
        """
        Проверяем, что для мобилок иконки категории отображаются, а для десктопа – нет.
        """
        locator = AppPageLocators.CATEGORY_ICONS

        if self.driver.is_mobile:
            with allure.step('Проверка, что иконки категорий отображаются'):
                self.get_visible_element(locator)
        else:
            with allure.step('Проверка, что иконки категорий не отображаются'):
                self.element_invisible(locator)

    @allure.step('Скролл к карусели "Игры для вас"')
    def scroll_to_games_for_you(self):
        self.scroll_to_web_element(self.get_present_element(AppPageLocators.SIMILAR_GAMES_CAROUSEL))

    @allure.step('Проверка ключевых элементов карусели "Игры для вас"')
    def soft_check_elements_games_for_you_carousel(self):
        """Метод, для проверки ключевых элементов карусели "Игры для вас" софт-ассертами."""
        soft_assert = SoftAsserts()
        soft_assert.assert_true(
            self.is_element_visible(AppPageLocators.SIMILAR_GAMES_TITLE),
            f'Не нашли заголовок "Игры для вас" с локатором {AppPageLocators.SIMILAR_GAMES_TITLE}',
        )
        soft_assert.assert_true(
            self.are_elements_visible(AppPageLocators.SIMILAR_GAMES_LIST_OF_GAMES),
            f'Не нашли заголовок игры с локатором {AppPageLocators.SIMILAR_GAMES_LIST_OF_GAMES}',
        )
        similar_games_right_locator = insert_data_into_locator(AppPageLocators.SIMILAR_GAMES_ARROW, 'Right')
        if self.driver.is_mobile:
            soft_assert.assert_false(
                self.is_element_visible(similar_games_right_locator, timeout=2),
                f'Нашли стрелку с локатором {similar_games_right_locator}, но ее не должно быть на тачах',
            )
        else:
            soft_assert.assert_true(
                self.is_element_visible(similar_games_right_locator),
                f'Не нашли стрелку с локатором {similar_games_right_locator}',
            )
        soft_assert.assert_all()

    @allure.step('Проверка заголовка "Игры для вас"')
    def check_similar_games_title(self, lang):
        expected_title = SIMILAR_GAMES_TITLE[self.driver.games_service][lang]
        similar_games_title = self.get_visible_element(AppPageLocators.SIMILAR_GAMES_TITLE).text
        assert (
            similar_games_title == expected_title
        ), f'Ожидали получить заголовок {expected_title}, получили {similar_games_title}'

    @allure.step('Открываем первую игру в карусели "Игры для вас"')
    def open_game_from_similar_games(self):
        games = self.get_visible_elements(AppPageLocators.SIMILAR_GAMES_LIST_OF_GAMES)
        first_similar_game = games[0]
        if self.driver.is_mobile:
            self.scroll_to_web_element(first_similar_game, align_to_top=False)
        first_similar_game.click()
        assert len(self.driver.window_handles) == 2, 'Не открылась новая вкладка с игрой, проверить клик'

    @allure.step('Проверяем, что ссылка содержит ожидаемый similar_games UTM query-параметр')
    def check_similar_games_utm_in_url(self, is_promo_badge_visible):
        expected_utm = 'utm_source=game_promo_similar_games' if is_promo_badge_visible else 'utm_source=similar_games'
        assert (
            expected_utm in self.driver.current_url
        ), f'Не получили {expected_utm} в url. Полученный url: "{self.driver.current_url}"'

    @allure.step('Проверка видимости блока "Игроки говорят"')
    def check_visible_players_say_block(self, game_name):
        try:
            with allure.step('Скролл к блоку "Игроки говорят" и проверка его видимости'):
                self.scroll_to_web_element(self.get_present_element(MainPageLocators.REVIEWS_SUMMARY_BLOCK))
                return True
        except TimeoutException:
            allure.attach(f'В игре {game_name} блок "Игроки говорят" не найден', name='Ошибка')
            return False

    @allure.step('Нажатие кнопки "Играть"')
    def click_play_button(self):
        self.element_clickable(AppPageLocators.PLAY_BUTTON).click()

    @allure.step('Проверка отображения попапа #info')
    def check_game_info_popup_context(self):
        if self.driver.is_mobile:  # на мобилке и десктопе разные модалки
            self.check_app_context(GamePageElements.APP_POPUP)
            self.get_visible_element(GamePageElements.APP_POPUP)
        else:
            self.check_app_context(AppPageLocators.APP_PAGE_MODAL)
            self.get_visible_element(AppPageLocators.APP_PAGE_MODAL)

        self.element_invisible(AppPageLocators.POPUP_HIDDEN)

    def soft_check_navigation_elements_on_game_info_popup(self, soft_assert: SoftAsserts):
        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_visible(GamePageLocators.CANCEL_BUTTON_MOBILE),
                f'Не нашли кнопку "Назад" с локатором {GamePageLocators.CANCEL_BUTTON_MOBILE}',
            )
            soft_assert.assert_true(
                self.is_element_visible(GamePagePurchaseModalLocators.BALANCE_REFILL_CLOSE_BUTTON_MOBILE),
                f'Не нашли крестик с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CLOSE_BUTTON_MOBILE}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_visible(self.close_button_locator),
                f'Не нашли кнопку "Назад" с локатором {self.close_button_locator}',
            )


class GamesAppPage(CommonAppPage):
    def __init__(self, driver):
        """
        При инициализации проверяем базовые элементы страницы: шапка (иконка игры, название, разработчик),
        кнопка играть, крестик, секция "Об игре", секция "Информация об игре"
        """
        super().__init__(driver)

        assert self.is_element_present(
            AppPageLocators.GAME_IMAGE, 10
        ), f'Не нашли элемент с локатором {AppPageLocators.GAME_IMAGE}'

        if self.driver.is_mobile:
            self.close_button_locator = AppPageLocators.MOBILE_BACK_BUTTON
        else:
            self.close_button_locator = AppPageLocators.CLOSE_BUTTON_CATALOGUE

    @allure.step('Проверка ключевых элементов страницы')
    def soft_check_elements_on_app_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы Информации об игре софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_elements_on_game_info_popup(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(AppPageLocators.PLAY_BUTTON),
            f'Не нашли кнопку играть с локатором {AppPageLocators.PLAY_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(self.close_button_locator),
            f'Не нашли кнопку закрытия попапа с локатором {self.close_button_locator}',
        )

    @allure.step('Нажатие кнопки "Логин" в лидерборде')
    def click_leaderboard_login(self):
        self.get_visible_element(AppPageLocators.LEADERBOARD_LOGIN_BUTTON, 10).click()

    @allure.step('Закрытие модалки "об игре"')
    def close_app_modal(self):
        self.element_clickable(self.close_button_locator).click()
        self.element_invisible(AppPageLocators.APP_PAGE_MODAL)

    @allure.step('Проверяем наличие атрибута alt в картинках страницы игры с информацией')
    def check_for_empty_alt_app_page(self, game_title: str):
        img_elements = self.get_present_elements(AppPageLocators.GAME_IMAGE)
        img_elements += self.get_present_elements(AppPageLocators.MEDIA_INFO_IMG)
        if self.driver.is_mobile:
            img_elements += self.get_present_elements(AppPageLocators.GAME_IMAGE_SCROLLED)

        pairs = []
        for img in img_elements:
            alt = img.get_attribute('alt')
            pairs.append((game_title, alt))

        similar_cards = self.get_present_elements(SimilarGamesLocators.SIMILAR_GAMES_TILE)
        pairs += collect_title_alt_pairs(
            similar_cards, SimilarGamesLocators.SIMILAR_GAMES_TITLE, SimilarGamesLocators.SIMILAR_GAMES_IMG, page=self
        )
        assert_text_pairs(pairs)

    @allure.step('Получение заголовка из описания игры')
    def get_description_title_text(self):
        return self.get_visible_element(AppPageLocators.DESCRIPTION_TITLE).text

    @allure.step('Получение текста из описания игры')
    def get_description_text(self):
        return self.get_visible_element(AppPageLocators.GAME_DESCRIPTION).text

    @allure.step('Получение заголовка из инструкции по игре')
    def get_instruction_title_text(self):
        return self.get_visible_element(AppPageLocators.GAME_INSTRUCTION_TITLE).text

    @allure.step('Получение текста из инструкции по игре')
    def get_instruction_text(self):
        return self.get_visible_element(AppPageLocators.GAME_INSTRUCTION_DESCRIPTION).text

    @allure.step('Получение элементов медиа-контента')
    def get_game_media_content_elements(self):
        return self.get_visible_elements(AppPageLocators.APP_MODAL_CARD)

    @allure.step('Получение текста кнопки "Играть"')
    def get_play_button_text(self):
        return self.get_visible_element(AppPageLocators.PLAY_BUTTON).text

    @allure.step('Получение названия игры')
    def get_game_title_text(self):
        return self.get_visible_element(AppPageLocators.GAME_TITLE).text


class PlayhopAppPage(CommonAppPage):
    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            PlayhopAppPageLocators.GAME_IMAGE, 10
        ), f'Не нашли элемент с локатором {PlayhopAppPageLocators.GAME_IMAGE}'

        if self.driver.is_mobile:
            self.close_button_locator = PlayhopAppPageLocators.MOBILE_BACK_BUTTON
        else:
            self.close_button_locator = PlayhopAppPageLocators.CLOSE_BUTTON_CATALOGUE

    @allure.step('Проверка ключевых элементов страницы с информацией об игре')
    def soft_check_elements_on_app_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы Информации об игре софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_elements_on_game_info_popup(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(PlayhopAppPageLocators.PLAY_BUTTON),
            f'Не нашли кнопку играть с локатором {PlayhopAppPageLocators.PLAY_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(self.close_button_locator),
            f'Не нашли кнопку закрытия попапа с локатором {self.close_button_locator}',
        )

    @allure.step('Закрытие модалки "об игре"')
    def close_app_modal(self):
        self.element_clickable(self.close_button_locator).click()
        self.element_invisible(PlayhopAppPageLocators.APP_PAGE_MODAL)

    @allure.step('Проверяем наличие атрибута alt в картинках страницы игры с информацией')
    def check_for_empty_alt_app_page(self, game_title: str):
        img_elements = self.get_present_elements(AppPageLocators.GAME_IMAGE)
        img_elements += self.get_present_elements(AppPageLocators.MEDIA_INFO_IMG)
        if self.driver.is_mobile:
            img_elements += self.get_present_elements(AppPageLocators.GAME_IMAGE_SCROLLED)

        pairs = []
        for img in img_elements:
            alt = img.get_attribute('alt')
            pairs.append((game_title, alt))

        similar_cards = self.get_present_elements(SimilarGamesLocators.SIMILAR_GAMES_TILE)
        pairs += collect_title_alt_pairs(
            similar_cards, SimilarGamesLocators.SIMILAR_GAMES_TITLE, SimilarGamesLocators.SIMILAR_GAMES_IMG, page=self
        )
        assert_text_pairs(pairs)

    @allure.step('Получение заголовка из описания игры')
    def get_description_title_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.DESCRIPTION_TITLE).text

    @allure.step('Получение текста из описания игры')
    def get_description_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.GAME_DESCRIPTION).text

    @allure.step('Получение заголовка из инструкции по игре')
    def get_instruction_title_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.GAME_INSTRUCTION_TITLE).text

    @allure.step('Получение текста из инструкции по игре')
    def get_instruction_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.GAME_INSTRUCTION_DESCRIPTION).text

    @allure.step('Получение элементов медиа-контента')
    def get_game_media_content_elements(self):
        return self.get_visible_elements(PlayhopAppPageLocators.APP_MODAL_CARD)

    @allure.step('Получение текста кнопки "Играть"')
    def get_play_button_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.PLAY_BUTTON).text

    @allure.step('Получение названия игры')
    def get_game_title_text(self):
        return self.get_visible_element(PlayhopAppPageLocators.GAME_TITLE).text
