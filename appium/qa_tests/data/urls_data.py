from data.services_config_data import ServiceNames

COMMON_IMAGE_URL = 'https://yastatic.net/s3/games-static/static-data/images/payments/{}-icon'
YANGO_IMAGE_URL = '/yango/cdn/games-static/static-data/images/payments/{}-icon'
LOGO_WITHOUT_YANDEX_URL_IN_GAME = {
    'ru': 'https://yastatic.net/s3/games-static/static-data/images/single-logo/games/empty_color_bgdark_ru.png',
    'en': 'https://yastatic.net/s3/games-static/static-data/images/single-logo/games/empty_color_bgdark_en.png',
}
LOGO_WITHOUT_YANDEX_URL_IN_CATALOGUE = {
    'ru': 'https://yastatic.net/s3/games-static/static-data/images/single-logo/games/empty_color_bgdark_ru.png',
    'en': 'https://yastatic.net/s3/games-static/static-data/images/single-logo/games/empty_color_bgdark_en.png',
}

BACKGROUND_URL_COMMON = 'cdn/games-static/static-data/images/background/'
BACKGROUND_IMAGES_PER_THEME = {
    'dark': {
        'desktop': f'{BACKGROUND_URL_COMMON}background-dark-new.jpg',
        'mobile': f'{BACKGROUND_URL_COMMON}mobile-background-dark-new.jpg',
    },
    'light': {
        'desktop': f'{BACKGROUND_URL_COMMON}background-light.jpg',
        'mobile': f'{BACKGROUND_URL_COMMON}mobile-background-light.jpg',
    },
    'dark-purple': {
        'desktop': f'{BACKGROUND_URL_COMMON}background-dark-purple.jpg',
        'mobile': f'{BACKGROUND_URL_COMMON}mobile-background-dark-purple.jpg',
    },
    'dark-green': {
        'desktop': f'{BACKGROUND_URL_COMMON}background-dark-green.jpg',
        'mobile': f'{BACKGROUND_URL_COMMON}mobile-background-dark-green.jpg',
    },
}

BACKGROUND_IMAGE_URLS = {
    ServiceNames.YANDEX: BACKGROUND_IMAGES_PER_THEME['dark-purple'],
    ServiceNames.PLAYHOP: BACKGROUND_IMAGES_PER_THEME['dark-green'],
    ServiceNames.GAMETOK: BACKGROUND_IMAGES_PER_THEME['dark'],
    ServiceNames.ALLWEBGAMES: BACKGROUND_IMAGES_PER_THEME['dark'],
    ServiceNames.WOWSPIELE: BACKGROUND_IMAGES_PER_THEME['light'],
    ServiceNames.JUEGOCASA: BACKGROUND_IMAGES_PER_THEME['light'],
    ServiceNames.YANGO: BACKGROUND_IMAGES_PER_THEME['dark'],
}
