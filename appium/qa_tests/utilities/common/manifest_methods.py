import allure
import requests

from utilities.common.string_methods import normalize_strings_in_json
from data.infra_const import UA_POSTFIX
from data.langs_domains import LANG_EN
from data.manifest import ManifestLocale


@allure.step('Получение содержимого манифеста')
def get_manifest_content(driver, url, lang):
    """Кастомный метод (оригинал называется _get_selenium в модуле conftest.py). Сделан специально
    для проброса параметров манифеста в урл (так как methog="get" по дефолту затирает
    все параметры после '?'). Подробнее можно почитать тут
    https://stackoverflow.com/questions/1116019/when-submitting-a-get-form-the-query-string-is-removed-from-the-action-url
    """

    manifest = driver.execute_script(
        f"""
            return fetch('{url}')
                .then(response => response.json())
        """
    )
    manifest_normalized = normalize_strings_in_json(manifest)
    return manifest_normalized


@allure.step('Поиск ошибок в ссылках на иконки в манифесте')
def get_manifest_icon_errors(manifest_content, config):
    """Метод принимает json и проходится по каждой ссылке в списке icons.
    Если какая-то ссылка отдала ошибку, эта ссылка будет добавлена в список error_list"""
    error_list = []
    verify = True if config.ENV == 'production' else False
    headers = {'User-Agent': UA_POSTFIX}
    for i in manifest_content.get('icons'):
        if (
            requests.get(i.get('src'), verify=verify, headers=headers).status_code != 200
        ):  # Добавил verify=False на случай, если гоняем не прод
            error_list.append(i.get('src'))
        return error_list


def form_url(config, lang, is_game=False):
    """Так как каждый тест в этом модуле применим и для playhop,
    заведен этот метод, который и будет решать, каким способом формировать урл"""
    if config.INT_SERVICE:
        formed_url = form_url_playhop(config, lang, is_game=True) if is_game else form_url_playhop(config, lang)
    else:
        formed_url = form_url_games(config, lang, is_game=True) if is_game else form_url_games(config, lang)
    return formed_url


def form_url_games(config, lang, is_game=False):
    """Метод формирует урл в зависимости от того, какой язык ему передан и
    является ли тестируемый объект игрой"""
    custom_tld = getattr(
        ManifestLocale, lang.upper(), ManifestLocale.DEFAULT
    ).value  # Получаем значение поля ManifestLocale в зависимости от lang. Если такого lang нет, получаем то,
    # что лежит в DEFAULT
    if (
        is_game and lang == ManifestLocale.RU.value
    ):  # В этом блоке, если это игра и мы проверяем ru локаль, то ходим на ru версию игры на ru домене
        url = config.GAME_URL_1212  # url - основная часть урла, куда позже будут докинуты нужные параметры или домены
    elif is_game:
        url = config.start_url(url=config.GAME_URL_1212, custom_tld='com')
    else:
        url = (
            config.MAIN_URL if lang == ManifestLocale.RU.value else config.MAIN_URL_COM
        )  # Если это не игра вовсе, то смотрим, в какой каталог (ru или не ru) нам идти

    if (
        custom_tld == ManifestLocale.AR.value
    ):  # В этом блоке формируется уже непосредственно сам url, который будем дергать (открывая игру или каталог)
        # Для ar локали, если это игра, то формируем урл в виде yandex.com/games/ar/app/..., иначе yandex.com/games/ar
        formed_url = config.start_url(url=url, lang=lang, straight=True)
    else:
        formed_url = config.start_url(
            custom_tld=custom_tld, url=url
        )  # Для всех остальных случаев url формируется стандартно (например, если в ManifestLocale нашелся com.tr,
        # то домен будет сформирован в виде yandex.com.tr/games. Если домен X, то домен будет yandex.X/games

    return formed_url


def form_url_playhop(config, lang, is_game=False):
    """Формирование урла для playhop. Понадобился, потому что, в отличие games, у playhop
    нет других доменов, кроме com, следовательно, для некоторых значений из ManifestLocale нужна будет своя
    обработка и для него будет достаточно проверить стандартный запуск,
    параметр lang и языковую поддиректорию (playhop.com/ar)"""
    custom_tld = getattr(ManifestLocale, lang.upper(), ManifestLocale.DEFAULT).value

    if lang in ManifestLocale.DEFAULT.value or lang == LANG_EN:
        formed_url = config.start_url(url=config.GAME_URL_1212) if is_game else config.start_url(custom_tld=custom_tld)
    elif lang in ManifestLocale.AR.value:
        formed_url = (
            config.start_url(url=config.GAME_URL_1212, lang=lang, straight=True)
            if is_game
            else config.start_url(url=config.MAIN_URL, lang=lang, straight=True)
        )
    else:
        base_url = config.GAME_URL_1212 if is_game else config.MAIN_URL
        formed_url = config.start_url(url=base_url, lang=lang)
    return formed_url
