import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
import requests
from selenium.webdriver.common.by import By

from pages.catalogue.catalogue_pages import CommonCataloguePage
from locators.best_games_page_locators import BestGamesPageLocators
from utilities.catalogue.best_games.schema_helpers import (
    get_article_schema_org,
    get_image_field_from_article_schema_org,
)


class BestGamesPage(CommonCataloguePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            BestGamesPageLocators.BEST_GAMES_PAGE, 5
        ), f'Не нашли элемент с локатором {BestGamesPageLocators.BEST_GAMES_PAGE}'

    def click_expand_accordion(self):
        expand_button = self.element_clickable(BestGamesPageLocators.BEST_GAMES_ACCORDION_TITLE, 5)
        expand_button.click()

    @allure.step('Проверка элементов страницы Best Games')
    def soft_check_best_games_page(self, soft_assert: SoftAsserts):
        """Метод для проверки страницы Best Games с софт-ассертами."""

        # Проверка текстовых и медиа-локаторов страницы
        page_elements = [
            (BestGamesPageLocators.BEST_GAMES_TITLE_PICTURE, 'Не нашли титульную картинку с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_INTRO_TEXT, 'Не нашли вводное описание страницы с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_GAME_TITLE, 'Не нашли нигде заголовки у игр с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_PLAY_BUTTON, 'Не нашли кнопку "Играть" с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_GAME_CATEGORY, 'Не нашли категории у игр с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_DEVELOPER_NAME, 'Не нашли имя разработчика с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_RELEASE_DATE, 'Не нашли дату релиза игры с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_GAME_PLATFORMS, 'Не нашли поддерживаемые платформы с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_GAME_CARD, 'Не нашли карточку игры с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_GAME_SCREENSHOT, 'Не нашли скриншот игры с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_OUTRO_TEXT, 'Не нашли завершающее описание страницы с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_FAQ_BLOCK, 'Не нашли FAQ блок с локатором {}'),
            (BestGamesPageLocators.BEST_GAMES_ACCORDION_TITLE, 'Не нашли заголовок раскрывающегося элемента {}'),
            (BestGamesPageLocators.BEST_GAMES_CONTENT_LIST, 'Не нашли список игр Contents с локатором {}'),
        ]

        for locator, message in page_elements:
            self.soft_check_element(soft_assert, locator, message.format(locator))

        # Проверка рейтинговых локаторов в зависимости от окружения
        rating_locators = {
            'quality_index': (
                BestGamesPageLocators.BEST_GAMES_QUALITY_RATING_MOBILE
                if self.driver.is_mobile
                else BestGamesPageLocators.BEST_GAMES_QUALITY_RATING
            ),
            'users_raiting': (
                BestGamesPageLocators.BEST_GAMES_USERS_RATING_MOBILE
                if self.driver.is_mobile
                else BestGamesPageLocators.BEST_GAMES_USERS_RATING
            ),
        }

        for rating_type, locator in rating_locators.items():
            self.soft_check_element(soft_assert, locator, f'Не нашли {rating_type} рейтинг с локатором {locator}')

        # Скроллим до низа страницы для мобильной версии (так как иначе в DOM-объекте не прогружен аккордеон-элемент)
        if self.driver.is_mobile:
            self.scroll_to_bottom()

        # Раскрытие аккордеона и проверка его содержимого
        self.click_expand_accordion()
        self.soft_check_element(
            soft_assert,
            BestGamesPageLocators.BEST_GAMES_ACCORDION_DESCRIPTION,
            f'Не нашли описание в раскрывающемся элементе {BestGamesPageLocators.BEST_GAMES_ACCORDION_DESCRIPTION}',
        )

        # Проверка кнопки 'View All Games'
        self.soft_check_element(
            soft_assert,
            BestGamesPageLocators.BEST_GAMES_VIEW_ALL_GAMES_BUTTON,
            f'Не нашли кнопку View All Games с локатором {BestGamesPageLocators.BEST_GAMES_VIEW_ALL_GAMES_BUTTON}',
        )

    @allure.step('Проверка секции Contents на странице Best Games')
    def soft_check_contents_list(self, soft_assert: SoftAsserts):
        expected_content_num = 20
        content_list_element = self.get_visible_element(BestGamesPageLocators.BEST_GAMES_CONTENT_LIST)
        content_list = self.get_present_elements((By.TAG_NAME, 'li'), parent_element=content_list_element)

        soft_assert.assert_true(
            len(content_list) == expected_content_num,
            f'Ожидали в списке Contents {expected_content_num} элементов, но нашлось только {len(content_list)} элементов',
        )

    @allure.step('Проверка наличия базовых полей микроразмерки на странице Best Games Page')
    def soft_check_schema_org(self, soft_assert: SoftAsserts):
        expected_types_list = ['Article', 'FAQPage', 'SoftwareApplication', 'BreadcrumbList']
        parsed_schema_org = self.parse_json_ld_schema()

        items_list = [item.get('@type') for item in parsed_schema_org if item.get('@type')]

        for expected_type in expected_types_list:
            with allure.step(f"Проверка наличия '{expected_type}' в микроразметке"):
                soft_assert.assert_true(
                    expected_type in items_list,
                    f"Тип '{expected_type}' не найден в микроразметке. Нужно проверить вручную.",
                )

    @allure.step('Проверка наличия обязательных полей в Article и что они не пустые')
    def soft_check_article_inner_fields(self, soft_assert: SoftAsserts):
        expected_fields_list = [
            'headline',
            'description',
            'author',
            'datePublished',
            'dateModified',
            'image',
            'publisher',
        ]

        parsed_schema_org = self.parse_json_ld_schema()
        article_schema_org = get_article_schema_org(parsed_schema_org)

        for field in expected_fields_list:
            field_in_article = field in article_schema_org
            soft_assert.assert_true(
                field_in_article,
                f"Поле '{field}' не найдено в микроразметке Article. Нужно проверить вручную.",
            )
            if field_in_article:
                field_value = article_schema_org.get(field)
                soft_assert.assert_true(
                    field_value,
                    f"Поле '{field}' пустое в микроразметке Article. Нужно проверить вручную.",
                )

    @allure.step('Проверка поля image и доступности ссылок в нем')
    def check_image_field_in_article_schema_org(self, article_schema_org):
        images_list = get_image_field_from_article_schema_org(article_schema_org)
        with allure.step('Проверка количества изображений в поле image'):
            assert len(images_list) == 40, f'В поле image должно быть 40 изображений, но нашлось {len(images_list)}'
        with allure.step('Проверка наличия протокола https в ссылках'):
            for url in images_list:
                assert url.startswith('https://'), 'Ссылка в поле image должна начинаться с https://'

    @allure.step('Доступность ссылок в поле image')
    def check_image_field_links(self, article_schema_org):
        images_list = get_image_field_from_article_schema_org(article_schema_org)
        for url in images_list:
            response = requests.get(url, timeout=3)
            assert (
                response.ok
            ), f'Ссылка в поле image должна быть доступна c кодом 200, текущий код: {response.status_code}'
