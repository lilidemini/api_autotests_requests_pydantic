from data.services_config_data import ServiceNames

STANDARD_NAVBAR_ITEMS = [
    'burger__wrapper',
    'logo-link',
    'search__input',
    'Icon_type_search',
    'balance',
    'user-account',
]

ABOUT_GAME = {
    'ru': 'Об игре',
    'en': 'About game',
    'de': 'Informationen zum Spiel',
    'es': 'Información del juego',
}

HOW_TO_PLAY = {'ru': 'Как играть', 'en': 'How to play'}

LOGIN_LINK_TEXT = {
    'ru': 'Войдите',
    'en': 'Log in',
    'es': 'Iniciar sesión',
    'de': 'Anmelden',
}

GAME_SHARE_ITEMS = {
    'ru': ['ВКонтакте', 'Одноклассники', 'Telegram', 'WhatsApp', 'Скопировать ссылку'],
    'en': ['Twitter', 'reddit', 'Telegram', 'Pinterest', 'Copy link'],
    'de': ['Twitter', 'reddit', 'Telegram', 'Pinterest', 'Copy link'],
    'es': ['Twitter', 'reddit', 'Telegram', 'Pinterest', 'Copy link'],
}

ERROR_404_PAGE_TEXTS = {
    'ru': [
        "Ошибка 404",
        "Такой игры или страницы нет на сервисе.\nНиже несколько наших любимых игр, может, " "что-то подойдет 😍",
        "Эта игра недоступна из-за ограничений разработчика или правообладателя. Проверьте, не включен ли у вас VPN.\n"
        "В любом случае, мы нашли похожие игры, посмотрите подборку ниже",
        "Топ-игры",
    ],
    'en': [
        "Error 404",
        "We couldn't find that page or game,\nbut here are some of our favorites. Maybe you'll like them too 😍",
        "This game is currently unavailable due to restrictions from the developer or copyright holder.\n"
        "Try another from our collection of similar games below",
        "Top",
    ],
    'de': [
        "Fehlermeldung 404",
        "Dieses Spiel bzw. diese Seite wird vom Service nicht angeboten.\nHier sind einige unserer Favoriten. Vielleicht gefallen sie Ihnen auch 😍",
        "Dieses Spiel ist aktuell wegen der Beschränkungen des Entwicklers oder des Urheberrecht-Inhabers nicht verfügbar.\n"
        "Wir haben für Sie ähnliche Spiele ausgesucht, siehe unten",
        "Oberen",
    ],
    'es': [
        'Error 404',
        'No pudimos encontrar esa página o juego,\npero aquí están algunos de nuestros favoritos. Quizá a ti también te gusten 😍',
        'Este juego no está disponible en estos momentos debido a restricciones del desarrollador o del titular de los derechos de autor.\n'
        'Prueba otro de nuestra colección de juegos similares',
        'Arriba',
    ],
}

ANIMATED_LOGO_SRC_PLAYHOP = 'https://yastatic.net/s3/games-static/static-data/images/animations/shortcut/playhop.png'
ANIMATED_LOGO_SRC = 'https://yastatic.net/s3/games-static/static-data/images/animations/shortcut/yandex.png'

YOUR_BALANCE_TEXT = {
    'ru': 'Ваш баланс',
    'en': 'Your balance',
    'de': 'Dein Guthaben',
    'es': 'Su saldo',
    'ar': 'رصيدك',
}

TOP_UP_BALANCE_EMPTY_TEXT = {
    'ru': 'Пополнить баланс на …',
    'en': 'Top up your balance by …',
    'de': 'Guthaben aufladen um …',
    'es': 'Recarga de saldo por …',
}

TOP_UP_BALANCE_NON_EMPTY_TEXT = {
    'ru': 'Пополнить баланс на {} за {}',
    'en': 'Top up your balance by {} for {}',
    'de': 'Guthaben aufladen um {} für {}',
    'es': 'Recarga de saldo por {} por {}',
}

PRICE_FOR_TEXT = {
    'ru': 'за',
    'en': 'for',
    'de': 'für',
    'es': 'por',
}

PAY_BUTTON_TEXT = {
    'ru': 'Оплатить',
    'en': 'Pay',
    'de': 'zahlen',
    'es': 'Pagar',
}

PAY_BUTTON_INAPP_TEXT = {
    'ru': 'Заплатить',
    'en': 'Pay',
    'de': 'Bezahlen',
    'es': 'Paga',
}

EMAIL_HEADER_TEXTS = [
    'EMAIL',
    'ЭЛЕКТРОННАЯ ПОЧТА',
    'E-MAIL',
    'CORREO ELECTRÓNICO',
]


BUY_CURRENCY_BUTTON_TEXT = {
    ServiceNames.YANDEX: {
        'ru': 'Пополнить баланс',
        'en': 'Top up your balance',
        'ar': 'اشحن رصيدك',
    },
    ServiceNames.PLAYHOP: {
        'ru': 'Купить Хопы',
        'en': 'Buy Hops',
        'ar': 'اشترِ هوبز',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'Buy Coins',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Münzen kaufen',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Comprar Monedas',
    },
    ServiceNames.YANGO: {
        'en': 'Buy Coins',
    },
}


SEARCH_INPUT_PLACEHOLDER_TEXT = {
    ServiceNames.YANDEX: {
        'ru': 'Найти игру или жанр',
        'en': 'Find game or genre',
    },
    ServiceNames.PLAYHOP: {'en': 'Find game or genre'},
    ServiceNames.ALLWEBGAMES: {'en': 'Find game or genre'},
    ServiceNames.WOWSPIELE: {'de': 'Ein Spiel oder ein Genre finden'},
    ServiceNames.JUEGOCASA: {'es': 'Buscar juego o género'},
    ServiceNames.GAMETOK: {'en': 'Find game or genre'},
    ServiceNames.YANGO: {'en': 'Find game or genre'},
}

EMAIL_NEXT_BUTTON_TEXT = {
    'desktop': {
        'ru': 'Далее',
        'en': 'Next',
        'de': 'Weiter',
        'es': 'Siguiente',
    },
    'mobile': {
        'ru': 'Далее',
        'en': 'To pay, enter your email',
        'de': 'Zur Bezahlung geben Sie Ihre E-Mail ein',
        'es': 'Para pagar, introduce tu correo electrónico',
    },
}

FEED_UPDATE_BUTTON = {
    'ru': 'Обновить',
    'en': 'Update',
    'de': 'Aktualisieren',
    'es': 'Actualizar',
}

NEW_BADGE_TEXT = {
    'ru': 'Новая игра',
    'en': 'New game',
    'de': 'Neues Spiel',
    'es': 'Nuevo juego',
    'ar': 'لعبة جديدة',
}

DEAL_BADGE_TEXT = {
    'ru': 'Акция',
    'en': 'Deal',
    'de': 'Sonderangebot',
    'es': 'Oferta',
    'ar': 'صفقة',
}

TOP_BADGE_TEXT = {
    'ru': 'Топовая',
    'en': 'Top',
    'de': 'Top',
    'es': 'Top',
    'ar': 'أعلى',
}
