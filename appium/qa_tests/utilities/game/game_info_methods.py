import allure
import pytest

from utilities.api_helpers.base_client import APIHelper


def get_game_info(config, game_id: int) -> dict:
    """
    Метод для получения информации об игре по API. В результате возвращается словарь с такими данными как:
    developer (id, name, transliteratedName) / title / categoriesNames (например, casual, kids) и многое другое.
    """
    helper = APIHelper(config)
    return helper.get_game_info(url=config.MAIN_URL, game_id=game_id)


@allure.step('Получение возрастного рейтинга из информации об игре по API')
def get_game_age_rating(config, game_id: int) -> int:
    game_info = get_game_info(config, game_id)
    age_rating = game_info.get('game', None).get('features', None).get('age_rating')
    assert age_rating, f'Получили значение None для игры {game_id}'
    return int(age_rating.rstrip('+'))


@allure.step('Получение игры без рейтинга пользователей')
def get_game_without_rating(config, game_ids: list) -> int:
    for game in game_ids:
        game_info = get_game_info(config, game)
        if game_info := game_info.get('game'):
            rating = game_info.get('rating')
            gqrating = game_info.get('gqRating')
            if not rating and not gqrating:
                return game
    pytest.fail('Не смогли найти игру с нулевыми рейтингами')
