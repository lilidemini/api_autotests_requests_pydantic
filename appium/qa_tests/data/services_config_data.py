from dataclasses import dataclass, field
from enum import StrEnum

from data.service_paths import (
    ServicePaths,
    yandex_com_tr_paths,
    allwebgames_paths,
    wowspiele_paths,
    juegocasa_paths,
    PathKeys,
)


class ServiceNames(StrEnum):
    YANDEX = 'yandex'
    PLAYHOP = 'playhop'
    ALLWEBGAMES = 'allwebgames'
    GAMETOK = 'gametok'
    WOWSPIELE = 'wowspiele'
    JUEGOCASA = 'juegocasa'
    YANGO = 'yango'


INT_SERVICES = [
    ServiceNames.PLAYHOP,
    ServiceNames.ALLWEBGAMES,
    ServiceNames.WOWSPIELE,
    ServiceNames.JUEGOCASA,
    ServiceNames.YANGO,
]  # список международных сервисов
NON_ENG_INT_SERVICES = [ServiceNames.WOWSPIELE, ServiceNames.JUEGOCASA]  # не-англоязычные международные сервисы
XSOLLA_AUTH_SERVICES = [
    s for s in INT_SERVICES if s != ServiceNames.YANGO
]  # международные сервисы с xsolla-авторизацией (пока что все, кроме yango)
DISTRIB_SERVICES = [
    ServiceNames.GAMETOK,
]  # список дистрибуционных сервисов с "урезанным" функционалом и распространением через dist-app
DEFAULT_SERVICE_LIST = [
    s.value for s in ServiceNames if s not in DISTRIB_SERVICES
]  # все доступные домены для большинства тестов (исключаем дистрибуционные из-за их "урезанного" функционала)
MAIN_SERVICES = [ServiceNames.YANDEX, ServiceNames.PLAYHOP]  # только 2 "основных" домена
NON_GEO_RESTRICTED_SERVICES = [
    s for s in DEFAULT_SERVICE_LIST if s != ServiceNames.YANGO
]  # (ДЛЯ ПРОКСИ ТЕСТОВ) сервисы без гео ограничений, в которых предполагается работа в EU/USA (например, все дефолтные кроме Yango)


@dataclass
class ServiceConfig:
    name: str
    enum_name_value: ServiceNames
    url_base: str  # как основа ссылки в make_url в conftest
    domain_postfix: str  # обязательная часть пути после основной части домена (e.g. 'games/')
    domain_path: str  # доменный путь, используемый разработкой
    main_tld_list: list  # e.g. ['ru', 'com'] у большинства кейсов (для крауд авторизации и применения экспериментов)
    crowd_tld_list: list  # tld для staff-авторизации на краудтестинге
    excluded_lang: list  # языки для исключения в тест прогоне (например, 'ru' для Playhop)
    experiments_available: bool  # доступно ли залипание в эксперименты на сервисе
    currency: str  # валюта
    currency_text: dict  # текст покупки валюты
    main_international_tld: str = 'com'  # для прокидывания куки в прокси тестах и формирования межнар ссылок
    default_int_lang: str = 'en'  # основной международный язык сервиса
    screen_resolution: tuple = (1366, 768)
    domain_paths_mapping: dict[str, ServicePaths] = field(default_factory=dict)
    current_paths_key: str = PathKeys.DEFAULT  # поле для установки недефолтного ключа TLD домена (для paths путей)

    def __post_init__(self):
        if not self.domain_paths_mapping:
            self.domain_paths_mapping = {PathKeys.DEFAULT: ServicePaths()}

    @property
    def paths(self) -> ServicePaths:
        # возвращаем дефолтный набор путей сервиса, если в сервис конфиге не указан отдельный current_paths_key
        default_dict = self.domain_paths_mapping[PathKeys.DEFAULT]
        return self.domain_paths_mapping.get(self.current_paths_key, default_dict)

    @property
    def cookie_domains(self):
        # returns dict like {'com': '.yandex.com', 'ru': '.yandex.ru'}
        return dict(zip(self.main_tld_list, [f'.{self.enum_name_value}.{domain}' for domain in self.main_tld_list]))

    @property
    def main_domains(self):
        # returns list like ['yandex.ru', 'yandex.com']
        return [f'{self.enum_name_value}.{tld}' for tld in self.main_tld_list]


yandex_conf = ServiceConfig(
    name='Yandex.Games',
    enum_name_value=ServiceNames.YANDEX,
    url_base='yandex.ru/games/',
    domain_postfix='games/',
    domain_path='yandex.games',
    main_tld_list=['ru', 'com', 'kz', 'by', 'com.tr'],
    crowd_tld_list=['ru', 'com', 'kz', 'by', 'fr', 'com.tr'],
    excluded_lang=['de', 'es'],
    experiments_available=True,
    currency='yan-coin',
    currency_text={'ru': 'ян', 'en': 'YAN', 'ar': 'YAN'},
    domain_paths_mapping={
        PathKeys.DEFAULT: ServicePaths(),
        PathKeys.COM_TR: yandex_com_tr_paths,
    },
)
playhop_conf = ServiceConfig(
    name='Playhop',
    enum_name_value=ServiceNames.PLAYHOP,
    url_base='playhop.com/',
    domain_postfix='',
    domain_path='playhop.com',
    main_tld_list=['com'],
    crowd_tld_list=['com'],
    excluded_lang=['ru', 'de', 'es', 'pt'],
    experiments_available=True,
    currency='hop',
    currency_text={'en': 'Hop', 'ar': 'Hop'},
)
allwebgames_conf = ServiceConfig(
    name='AllWebGames',
    enum_name_value=ServiceNames.ALLWEBGAMES,
    url_base='allwebgames.com/',
    domain_postfix='',
    domain_path='allwebgames.com',
    main_tld_list=['com'],
    crowd_tld_list=['com'],
    excluded_lang=['ru', 'ar', 'ua', 'be', 'kz', 'kk', 'de', 'es', 'pt'],
    experiments_available=True,
    currency='con',
    currency_text={'en': 'Coin'},
    domain_paths_mapping={PathKeys.DEFAULT: allwebgames_paths},
)

gametok_conf = ServiceConfig(
    name='Gametok',
    enum_name_value=ServiceNames.GAMETOK,
    url_base='gametok.com/',
    domain_postfix='',
    domain_path='',
    main_tld_list=['com'],
    crowd_tld_list=['com'],
    excluded_lang=['ru', 'ar', 'ua', 'be', 'kz', 'kk', 'es', 'ja', 'tr', 'uz', 'de', 'pt'],
    experiments_available=True,
    currency='',
    currency_text={},
)

wowspiele_conf = ServiceConfig(
    name='WowSpiele',
    enum_name_value=ServiceNames.WOWSPIELE,
    url_base='wowspiele.de/',
    domain_postfix='',
    domain_path='wowspiele.de',
    main_tld_list=['de'],
    crowd_tld_list=['de'],
    excluded_lang=['ru', 'en', 'ar', 'ua', 'be', 'kz', 'kk', 'es', 'ja', 'tr', 'uz', 'com.tr', 'com', 'pt'],
    experiments_available=True,
    currency='con',
    currency_text={'de': 'Coin'},
    main_international_tld='de',
    default_int_lang='de',
    screen_resolution=(1366, 830),
    domain_paths_mapping={PathKeys.DEFAULT: wowspiele_paths},
)

juegocasa_conf = ServiceConfig(
    name='JuegoCasa',
    enum_name_value=ServiceNames.JUEGOCASA,
    url_base='juegocasa.com/',
    domain_postfix='',
    domain_path='juegocasa.com',
    main_tld_list=['com'],
    crowd_tld_list=['com'],
    excluded_lang=['ru', 'en', 'ar', 'ua', 'be', 'kz', 'kk', 'ja', 'tr', 'uz', 'com.tr', 'com', 'de', 'pt'],
    experiments_available=True,
    currency='con',
    currency_text={'es': 'Coin'},
    default_int_lang='es',
    screen_resolution=(1366, 830),
    domain_paths_mapping={PathKeys.DEFAULT: juegocasa_paths},
)

yango_conf = ServiceConfig(
    name='Yango',
    enum_name_value=ServiceNames.YANGO,
    url_base='games.yango.com/',
    domain_postfix='',
    domain_path='yango.com_games',
    main_tld_list=['com'],
    crowd_tld_list=['com'],
    excluded_lang=['ru', 'ar', 'ua', 'be', 'kz', 'kk', 'ja', 'tr', 'uz', 'com.tr', 'de', 'es', 'pt'],
    experiments_available=True,
    currency='con',
    currency_text={'en': 'Coin'},
)

services = {
    ServiceNames.YANDEX: yandex_conf,
    ServiceNames.PLAYHOP: playhop_conf,
    ServiceNames.ALLWEBGAMES: allwebgames_conf,
    ServiceNames.GAMETOK: gametok_conf,
    ServiceNames.WOWSPIELE: wowspiele_conf,
    ServiceNames.JUEGOCASA: juegocasa_conf,
    ServiceNames.YANGO: yango_conf,
}
