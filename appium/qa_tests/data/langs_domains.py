LANG_EN = 'en'
LANG_RU = 'ru'
INT_LANGS = [LANG_EN, 'de', 'es']  # основные зарубежные языки порталов (без RU)
DEFAULT_LANGS = [LANG_RU, *INT_LANGS]  # основные языки всех порталов (RU + 20 доменов)
DEFAULT_LANGS_WITH_RTL = [*DEFAULT_LANGS, 'ar']  # основные языки всех порталов (включая 20 доменов)
MAIN_LANGS = [LANG_RU, LANG_EN, 'be', 'kk', 'ua', 'uz', 'ja', 'tr', 'es']

GENERAL_UNSUPPORTED_LANG = [
    'af',
    'am',
    'bn',
    'da',
    'el',
    'et',
    'eu',
    'fi',
    'gl',
    'hr',
    'is',
    'km',
    'kn',
    'ko',
    'ky',
    'lo',
    'lt',
    'lv',
    'mk',
    'ml',
    'mn',
    'mr',
    'ms',
    'my',
    'ne',
    'no',
    'si',
    'sl',
    'sv',
    'sw',
    'ta',
    'te',
    'tg',
    'tl',
    'ur',
    'zu',
]

GAMES_UNSUPPORTED_LANG = ['bg', 'ca', 'cs', 'de', 'es', 'fr', 'hu', 'it', 'nl', 'pl', 'pt', 'ro', 'sk']

ALTERNATE_COMMON_SUB_DOMAIN = [
    'ar',
    'az',
    'fa',
    'he',
    'hi',
    'hy',
    'id',
    'ja',
    'ka',
    'sr',
    'th',
    'tk',
    'uk',
    'vi',
    'zh',
]
ALTERNATE_COMMON_SUB_DOMAIN_PLAYHOP = [
    'ar',
    'az',
    'be',
    'bg',
    'ca',
    'cs',
    'de',
    'es',
    'fa',
    'fr',
    'he',
    'hi',
    'hu',
    'hy',
    'id',
    'it',
    'ja',
    'ka',
    'kk',
    'nl',
    'pl',
    'pt',
    'ro',
    'ru',
    'sk',
    'sr',
    'th',
    'tk',
    'tr',
    'uk',
    'uz',
    'vi',
    'zh',
]
ALTERNATE_MAIN_DOMAIN = [
    'com',  # для x-default / en
    'by',
    'kz',
    'ru',
    'uz',
    'com.tr',
]  # 'ua'- for a while

ALTERNATE_MAIN_DOMAIN_LANGS = [
    'x-default',
    'be',
    'en',
    'kk',
    'ru',
    'uz',
    'tr',
]

ALTERNATE_MAIN_DOMAIN_PLAYHOP = [
    'com',
]

ALTERNATE_DOMAINS = [x for x in ALTERNATE_COMMON_SUB_DOMAIN] + [x for x in ALTERNATE_MAIN_DOMAIN]
ALTERNATE_DOMAINS_PLAYHOP = [x for x in ALTERNATE_MAIN_DOMAIN_PLAYHOP] + [
    x for x in ALTERNATE_COMMON_SUB_DOMAIN_PLAYHOP
]

ALTERNATE_LANGS = [x for x in ALTERNATE_COMMON_SUB_DOMAIN] + [x for x in ALTERNATE_MAIN_DOMAIN_LANGS]

ALL_REAL_LANGS = [x for x in ALTERNATE_LANGS if x != 'x-default']

MAIN_DOMAIN_LANG_PAIRS = {
    'com': 'en',
    'kz': 'kk',
    'ru': 'ru',
    'uz': 'uz',
    'by': 'be',
    'com.tr': 'tr',
}

KUBR_LANG = {
    'ru',
    'kk',
    'uz',
    'be',
}

KUBR_DOMAINS = {
    'by',
    'kz',
    'ru',
    'uz',
}
