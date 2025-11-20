from dataclasses import dataclass
from enum import StrEnum


class PathTypes(StrEnum):
    CATEGORY = 'category'
    TAG = 'tag'
    APP = 'app'
    DIST_APP = 'dist-app'


@dataclass
class ServicePaths:
    app: str = 'app'  # конфиг URL paths - /games/config/shared/domains_paths_mapping/production/stable.json
    dist_app: str = 'dist-app'
    category: str = 'category'
    tag: str = 'tag'
    all_games: str = 'all-games'
    categories: str = 'categories'
    tags: str = 'tags'


class PathKeys(StrEnum):
    DEFAULT = 'default'
    COM_TR = 'com.tr'


yandex_com_tr_paths = ServicePaths(
    category='kategori', tag='etiket', all_games='tum-oyunlar', categories='kategoriler', tags='etiketler'
)

allwebgames_paths = ServicePaths(
    app='g',
    dist_app='dist-g',
    category='c',
    tag='t',
    all_games='all',
    categories='all-categories',
    tags='all-tags',
)

wowspiele_paths = ServicePaths(
    app='spiel',
    dist_app='dist-spiel',
    category='kategorie',
    tag='tag',
    all_games='alle-spiele',
    categories='alle-kategorien',
    tags='tags',
)

juegocasa_paths = ServicePaths(
    app='juego',
    dist_app='dist-juego',
    category='categoria',
    tag='tag',
    all_games='todos-los-juegos',
    categories='todas-las-categorias',
    tags='tags',
)
