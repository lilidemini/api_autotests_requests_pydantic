from data.services_config_data import ServiceNames


SUCCESS_BUY_BORDERS_DATA = {
    'login': {
        ServiceNames.YANDEX: {'mobile': (6, 6, 329, 278), 'desktop': (8, 11, 460, 278)},
        ServiceNames.PLAYHOP: {'mobile': (6, 6, 273, 145), 'desktop': (8, 11, 460, 145)},
    },
    'nologin': {
        ServiceNames.YANDEX: {
            'mobile': (6, 6, 335, 550),
            'desktop': {'ru': (8, 11, 460, 278), 'com': (8, 11, 460, 515)},
        },
        ServiceNames.PLAYHOP: {'mobile': (6, 6, 335, 411), 'desktop': {'com': (8, 11, 460, 545)}},
    },
}
