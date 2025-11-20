import json

import allure
import requests

from data.search_game_data import StickyLocation, MobileOrientation, AgeRating
from utilities.game_search.search_developer import get_eu_residents_developers, get_all_developers

"""
 В этом файле лежат методы, с помощью которых можно фильтровать текущие опубликованные игры по определенным параметрам.
 Более подробная инструкция находится тут - https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/filtracija-igr/
"""


@allure.step('Получаем список игр, опубликованных на данный момент')
def get_all_published_games():
    return json.loads(requests.request('GET', 'https://s3.mds.yandex.net/games-misc/export/games-all.json').text)


@allure.step('Получить список игр с нужным возрастным ограничением')
def get_games_with_actual_age_rating(age_rating: AgeRating, games):
    return [game for game in games if game['features']['age_rating'] == f"{age_rating.value}+"]


@allure.step('Получаем портретные игры со стиками сверху/снизу')
def get_games_with_mobile_portrait_expected_sticky_location(games, sticky_location: StickyLocation):
    return [
        game
        for game in games
        if game['features']['adv']['sticky']['mobile']['portrait'][sticky_location.value] is True
        and game['features']['orientation'] != 'landscape'
    ]


@allure.step('Получаем лендскейпные игры со стиками сверху/снизу/справа')
def get_games_with_mobile_landscape_expected_sticky_location(games, sticky_location: StickyLocation):
    games_with_both_platforms = get_mobile_and_desktop_optimized_games(games=games)
    return [
        game
        for game in games_with_both_platforms
        if (
            game['features']['adv']['sticky']['mobile']['landscape'][sticky_location.value] is True
            and game['features']['orientation'] == ('landscape' or 'none')
        )
    ]


@allure.step('Получаем игры, которые поддерживают покупки')
def get_games_which_allow_purchases(games):
    return [game for game in games if game['arePurchasesAllowed'] is True]


@allure.step('Получаем игры, которые работают только на десктопе')
def get_only_desktop_optimized_games(games):
    games_to_return = []
    for game in games:
        ios = game['features']['platforms']['ios'].values()
        android = game['features']['platforms']['android'].values()
        # Ищем, что все значения IOS и Android False
        if all(not value for value in ios) and all(not value for value in android):
            games_to_return.append(game)
    return games_to_return


@allure.step('Получаем игры, которые оптимизированы для ТВ')
def get_tv_optimized_games(games):
    games_to_return = []
    for game in games:
        if game['features']['platforms'].get('tv') is not None:
            tv = game['features']['platforms'].get('tv').values()
            if all(value for value in tv):
                games_to_return.append(game)
    return games_to_return


@allure.step('Получаем игры, которые работают только на тачах')
def get_only_mobile_optimized_games(games):
    games_to_return = []
    for game in games:
        ios = game['features']['platforms']['ios'].values()
        android = game['features']['platforms']['android'].values()
        desktop = game['features']['platforms']['desktop'].values()
        if all(value for value in ios) and all(value for value in android) and all(not value for value in desktop):
            games_to_return.append(game)
    return games_to_return


@allure.step('Получаем игры, которые работают и на тачах и на десктопе')
def get_mobile_and_desktop_optimized_games(games):
    games_to_return = []
    for game in games:
        ios = game['features']['platforms']['ios'].values()
        android = game['features']['platforms']['android'].values()
        desktop = game['features']['platforms']['desktop'].values()
        if all(value for value in ios) and all(value for value in android) and all(value for value in desktop):
            games_to_return.append(game)
    return games_to_return


@allure.step('Получаем игры, которые поддерживают только лендскейпную или портретную ориентацию')
def get_only_mobile_games_with_expected_orientation(games, orientation: MobileOrientation):
    games_to_return = []
    for game in games:
        ios = game['features']['platforms']['ios'].values()
        android = game['features']['platforms']['android'].values()
        desktop = game['features']['platforms']['desktop'].values()
        if all(value for value in ios) and all(value for value in android) and all(not value for value in desktop):
            games_to_return.append(game)
    return [game for game in games_to_return if game['features']['orientation'] == orientation.value]


@allure.step('Получаем игры, которые поддерживают обе ориентации (лендскейп и потрет)')
def get_both_orientation_games(games):
    return [game for game in games if game['features']['orientation'] == 'none']


@allure.step('Получаем игры, которые поддерживают облачное сохранение')
def get_games_with_cloud_saving(games):
    return [game for game in games if game['features']['cloud_save'] is True]


@allure.step('Получаем игры, разработчиков EU')
def get_eu_developers_games_ids():
    games_to_return = []
    devs = get_all_developers()
    eu_devs = get_eu_residents_developers(devs)
    all_games = get_all_published_games()
    for game in all_games:
        if game['publisherID'] in eu_devs:
            games_to_return.append(game)
    return games_to_return


@allure.step('Получаем полную информацию об игре')
def get_game_info(app_id):
    games = get_all_published_games()
    return [game for game in games if game['appID'] == app_id]


@allure.step('Получаем id игр')
def get_games_id(games):
    return [game['appID'] for game in games]


@allure.step('Получаем игры, которые доступны / не доступны в определенных странах')
def get_games_by_available_in_countrys(games, countrys_ids=[], available=True):
    games_to_return = []
    for game in games:
        bool_geos = []
        for country in countrys_ids:
            bool_geos.append(game['geo'][f'{country}'])
        if available:
            if all(bool_geos):
                games_to_return.append(game)
        else:
            if not all(bool_geos):
                games_to_return.append(game)
    return games_to_return


@allure.step('Извлечение ID игр со скриншотами, переведенными на {lang}')
def get_games_ids_with_translated_screenshots(games: list[dict], lang: str = 'en') -> set[int]:
    return set(
        map(
            lambda app: app['appID'],
            filter(
                lambda game: any(
                    screenshot.get('language', '') == lang for screenshot in game.get('screenshotsDesktop', [])
                )
                and any(screenshot.get('language', '') == lang for screenshot in game.get('screenshotsMobile', []))
                and game['extraInfo'].get('game_quality_index', {}).get('ru_and_close_overseas_rating', 0) > 60
                and game['extraInfo'].get('game_quality_index', {}).get('far_overseas_rating', 0) > 60
                and game['categoriesNames'],
                games,
            ),
        )
    )
