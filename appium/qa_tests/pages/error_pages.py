import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.catalogue_page_locators import CataloguePageLocators
from utilities.common.string_methods import clear_url_from_params
from data.error_page_data import TOP_GAMES_TAG_URLS, AMOUNT_OF_CARDS_IN_TOP_BLOCK
from utilities.common.utils import get_platform_type_by_testname
from pages.catalogue.catalogue_pages import CommonCataloguePage
from data.page_elements import ERROR_404_PAGE_TEXTS
from locators.error_page_locators import ErrorPageLocators
from retry import retry
from selenium.common.exceptions import TimeoutException


class ErrorPage(CommonCataloguePage):
    """Error page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            ErrorPageLocators.ERROR_PAGE
        ), f'Не нашли элемент с локатором {ErrorPageLocators.ERROR_PAGE}'

    @allure.step('Проверка элементов блока')
    def check_top_games_block(self, lang):
        self.get_visible_element(ErrorPageLocators.FEED_TOP_GAMES_BLOCK, 5)
        categorized_block = self.get_feed_blocks_to_check(
            ErrorPageLocators.FEED_TOP_GAMES_BLOCK, min_loaded_blocks_count=1, blocks_to_check=1
        )[0]
        name = self.get_feed_section_name(feed_block=categorized_block, recommended=True)
        block_link = clear_url_from_params(
            self.get_visible_element(ErrorPageLocators.FEED_HEADER_LINK).get_attribute('href')
        )

        soft_assert = SoftAsserts()
        soft_assert.assert_true(
            name == ERROR_404_PAGE_TEXTS[lang][3],
            f'Неверное название блока "{name}", ожидали {ERROR_404_PAGE_TEXTS[lang][3]}',
        )
        soft_assert.assert_true(
            block_link.endswith(TOP_GAMES_TAG_URLS[lang]),
            f'Ожидали что url заканчивается на {TOP_GAMES_TAG_URLS[lang]}, а получили {block_link}',
        )

        cards = self.get_game_cards(feed_block=categorized_block)

        games_in_top_block = self.get_expected_amount_of_game_card_in_top_block()
        soft_assert.assert_equal(
            len(cards),
            games_in_top_block,
            f'Ожидали {games_in_top_block} карточек в блоке {name}, но получили {len(cards)}',
        )

        soft_assert.assert_all()

    def get_expected_amount_of_game_card_in_top_block(self):
        platform_type = get_platform_type_by_testname(self.driver)
        return AMOUNT_OF_CARDS_IN_TOP_BLOCK[platform_type]

    @allure.step('Проверка элементов страницы 404')
    def check_restricted_404_page_components(self, lang: str, check_game_description=True):
        error_page_title_text = self.get_visible_element(ErrorPageLocators.TITLE).text
        error_page_description_text = self.get_visible_element(ErrorPageLocators.DESCRIPTION).text
        error_page_feed_header_text = self.get_visible_element(ErrorPageLocators.FEED_HEADER).text
        assert (
            ERROR_404_PAGE_TEXTS[lang][0] in error_page_title_text
        ), f'Ожидали "{ERROR_404_PAGE_TEXTS[lang][0]}" в заголовке на странице, но получили: {error_page_title_text}'
        if check_game_description:
            assert ERROR_404_PAGE_TEXTS[lang][2] in error_page_description_text, (
                f'Ожидали текст "{ERROR_404_PAGE_TEXTS[lang][2]}" на странице с ошибкой, '
                f'но получили: {error_page_description_text}'
            )
            assert (
                ERROR_404_PAGE_TEXTS[lang][3] in error_page_feed_header_text
            ), f'Ожидали текст "{ERROR_404_PAGE_TEXTS[lang][3]}", но получили: {error_page_feed_header_text}'

    @allure.step('Проверка текстов страницы 404')
    def check_404_page_texts(self, lang: str):
        error_page_title_text = self.get_visible_element(ErrorPageLocators.TITLE).text
        error_page_description_text = self.get_visible_element(ErrorPageLocators.DESCRIPTION).text
        assert ERROR_404_PAGE_TEXTS[lang][0] in error_page_title_text, (
            f'Ожидаемая надпись {ERROR_404_PAGE_TEXTS[lang][0]} отличается от фактической {error_page_title_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][1] in error_page_description_text, (
            f'Ожидаемое описание ошибки {ERROR_404_PAGE_TEXTS[lang][1]} '
            f'отличается от фактического {error_page_description_text}',
        )

    @allure.step('Открытие игры из слайдера похожих игр')
    def open_game_from_similar_games_slider(self):
        self.find_element_and_click(locator=ErrorPageLocators.SIMILAR_GAMES)

    @allure.step('Проверка элементов страницы ошибки')
    def soft_check_404_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки 404 страницы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(ErrorPageLocators.DESCRIPTION),
            f'Не нашли описание ошибки с локатором {ErrorPageLocators.DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(ErrorPageLocators.FEED_HEADER),
            f'Не нашли заголовок популярных игр с локатором {ErrorPageLocators.FEED_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(ErrorPageLocators.FEED_TOP_GAMES_BLOCK, 5),
            f'Не нашли блок с топ играми с локатором {ErrorPageLocators.FEED_TOP_GAMES_BLOCK}',
        )

    @retry(TimeoutException, tries=5, delay=0.5)
    def get_game_with_promo_badge_with_retries(self):
        with allure.step('Поиск промо-игры после рефреша'):
            self.driver.refresh()
            return self.element_clickable(CataloguePageLocators.GAME_CARD_WITH_PROMO_BADGE, timeout=3)
