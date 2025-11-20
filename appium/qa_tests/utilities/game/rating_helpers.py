import allure
from selenium.webdriver.remote.webelement import WebElement

from locators.game_page_locators import GamePageLocators
from data.games import RATING_BLOCK_DATA
from data.services_config_data import ServiceNames
from utilities.common.utils import get_expected_lang


@allure.step('Получаем ожидаемые значения текстов рейтинга')
def get_rating_texts_data(driver) -> tuple[str, str]:
    lang = get_expected_lang(driver)
    data = RATING_BLOCK_DATA[driver.games_service][lang]
    if driver.is_int_service:
        data['QUALITY'] = data['QUALITY'].format(driver.service_config.name)
    quality, rating = data['QUALITY'], data['RATING']
    return quality, rating


@allure.step('Проверка корректности значений рейтинга и оценок приложения')
def check_rating_values(
    expected_score_text: str,
    expected_rating_text: str,
    score_value: str | int,
    score_text: str,
    rating_value: str | float,
    rating_text: str,
) -> tuple[int, float]:
    score_value = int(score_value)
    assert 0 < score_value <= 100, f'Значение "{expected_score_text}" = "{score_value}"'
    assert (
        score_text == expected_score_text
    ), f'Тексты не соответствуют: ожидали "{expected_score_text}", получили "{score_text}"'

    if isinstance(rating_value, str):
        rating_value = float(rating_value.replace(',', '.'))
    assert 0 < rating_value <= 5, f'Значение "{expected_rating_text}" = "{rating_value}"'
    assert (
        rating_text == expected_rating_text
    ), f'Тексты не соответствуют: ожидали "{expected_rating_text}", получили "{rating_text}"'

    return score_value, rating_value


@allure.step('Проверка корректности пометки о возрасте')
def check_age_tag_values(age_tag_element: WebElement, expected_age: str, expected_color: str, color_name: str) -> None:
    tag_text = age_tag_element.text
    tag_color = age_tag_element.value_of_css_property('color')
    assert (
        tag_text == expected_age
    ), f'Ожидаемая пометка о возрасте "{expected_age}" не соответствует действительной "{tag_text}"'
    assert (
        tag_color == expected_color
    ), f'Цвет пометки о возрасте отличен от ожидаемого цвета "{color_name}". Полученное значение "{tag_color}"'


@allure.step('Проверка корректности отображения названия сервиса в рейтинге в гарде')
def check_service_name_values(service_name_tag_element: WebElement, expected_service_name: str) -> None:
    tag_text = service_name_tag_element.text
    assert (
        tag_text == expected_service_name
    ), f'Ожидаемое название сервиса "{expected_service_name}" не соответствует действительности "{tag_text}"'


@allure.step('Проверка корректности отображения цвета рейтинга игр на сервисе')
def check_rating_color_values(rating_color_tag_element: WebElement, expected_color: str, color_name: str) -> None:
    tag_color = rating_color_tag_element.value_of_css_property('background-color')
    assert (
        tag_color == expected_color
    ), f'Цвет рейтинга отличен от ожидаемого цвета "{color_name}". Полученное значение "{tag_color}"'


@allure.step('Проверка отсутствия рейтинга игроков')
def check_both_ratings_invisible(page):
    player_rating_locator = GamePageLocators.MENU_NEW_USERS_GAME_RATING
    service_rating_locator = GamePageLocators.GUARD_RATING_SERVICE_NAME

    page.element_invisible(player_rating_locator, timeout=2)
    page.element_invisible(service_rating_locator, timeout=2)


def get_expected_game_rating_color_per_service(service_name: ServiceNames) -> tuple:
    """
    Метод возвращает кортежи (цвет, название цвета) для игрового рейтинга в каталоге для указанного сервиса
    """
    match service_name:
        case ServiceNames.WOWSPIELE:
            high_rating_color = 'rgba(255, 102, 100, 1)', 'красный'
            low_rating_color = 'rgba(0, 0, 0, 0.8)', 'черный'
        case ServiceNames.JUEGOCASA:
            high_rating_color = 'rgba(255, 156, 55, 1)', 'оранжевый'
            low_rating_color = 'rgba(0, 0, 0, 0.8)', 'черный'
        case _:
            high_rating_color = 'rgba(51, 208, 67, 0.85)', 'зеленый'
            low_rating_color = 'rgba(119, 119, 119, 0.85)', 'серый'

    return high_rating_color, low_rating_color
