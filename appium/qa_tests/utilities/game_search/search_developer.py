import json

import allure
import requests

"""
 В этом файле лежат методы, с помощью которых можно получить информацию по разработчикам по определенным параметрам.
 Более подробная инструкция находится тут - https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/filtracija-igr/
"""


@allure.step('Получаем список разработчиков')
def get_all_developers():
    return json.loads(requests.request('GET', 'https://s3.mds.yandex.net/games-misc/export/developers-all.json').text)


@allure.step('Получить список разработчиков по имени')
def get_developers_by_name(developers, name):
    return [developer for developer in developers if developer['title'] == name]


@allure.step('Получить список разработчиков по Id')
def get_developers_by_id(developers, developer_id):
    return [developer for developer in developers if developer['id'] == developer_id]


@allure.step('Получить список разработчиков, которые являются резидентами EU')
def get_eu_residents_developers(developers):
    eu_developers = [
        developer['id'] for developer in developers if developer['extra_info']['moderation'].get('resident_eu') is True
    ]
    return eu_developers if eu_developers else 'Не нашли разработчиков с резиденством EU'
