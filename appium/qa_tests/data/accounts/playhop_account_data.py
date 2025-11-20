from data.accounts.base_accounts_data import XsollaAccount
from data.services_config_data import ServiceNames

LOGIN_PLAYHOP = 'playhop.autotests@ya.ru'
PASSWORD_PLAYHOP = 'H18oBTB7QCM7UwIcBS1FLiI='
USERNAME_PLAYHOP = 'Playhop Autotests'
"""Учётка Плейхопа с нулевым балансом хопов"""
LOGIN_PLAYHOP_NULL = 'playhop.autotests2@ya.ru'
PASSWORD_PLAYHOP_NULL = 'NmgyEhALRi4ZUwIcBS1FLiI='

LOGIN_DELETE_MY_GAMES_PLAYHOP = 'playhop.delete-games@ya.ru'
PASSWORD_DELETE_MY_GAMES_PLAYHOP = 'O1QsKz8lCBwPWzcCVWYeYA=='

# аккаунты для секси-оффера (не делайте на них покупки пожалуйста!)
LOGIN_SEXY_OFFER_PLAYHOP = 'yndx-user-sexy-offer@yandex.ru'
PASSWORD_SEXY_OFFER_PLAYHOP = 'O1QsKz8lCBwPWzcCRQ=='

# логин для покупок (только крауд и прод окружение)
LOGIN_PURCHASES_PLAYHOP_1 = 'yndx-games-purchases-01@yandex.ru'
PASSWORD_PURCHASES_PLAYHOP_1 = 'HVAsbkplVEt5CSIFFjdFICEMFXRy'

LOGIN_PURCHASES_2_PLAYHOP = 'yndx-games-purchases-02@yandex.ru'
PASSWORD_PURCHASES_2_PLAYHOP = 'HVAsbkplVEt5CSIFFjdFICEMFXRx'

LOGIN_PURCHASES_3_PLAYHOP = 'yndx-games-purchases-03@yandex.ru'
PASSWORD_PURCHASES_3_PLAYHOP = 'HVAsbkplVEt5CSIFFjdFICEMFXRw'

LOGIN_PURCHASES_4_PLAYHOP = 'yndx-games-purchases-04@yandex.ru'
PASSWORD_PURCHASES_4_PLAYHOP = 'HVAsbkplVEt5CSIFFjdFICEMFXR3'

LOGIN_PURCHASES_WITH_BALANCE_5_PLAYHOP = 'yndx-games-purchase-5@yandex.ru'
PASSWORD_PURCHASES_WITH_BALANCE_5_PLAYHOP = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASES_ZERO_BALANCE_PLAYHOP = 'yndx-games-purchases-5@yandex.ru'
PASSWORD_PURCHASES_ZERO_BALANCE_PLAYHOP = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASE_WITH_DOLLARS_PLAYHOP_1 = 'yndx-purchase-with-dollars@yandex.ru'
PASSWORD_PURCHASE_WITH_DOLLARS_PLAYHOP_1 = 'HVAsbko0EAoiXScCBzxMMjcaS20='

LOGIN_PURCHASE_WITH_DOLLARS_PLAYHOP_4 = 'yndx-purchase-with-dollars-4@yandex.ru'
PASSWORD_PURCHASE_WITH_DOLLARS_PLAYHOP_4 = 'HVAsbkowAAo+XiIFFjdFICEMFXR3'

LOGIN_PURCHASES_WITH_DOLLARS_AND_BALANCE_PLAYHOP_5 = 'yndx-purchase-with-dollars-5@yandex.ru'
PASSWORD_PURCHASES_WITH_DOLLARS_AND_BALANCE_PLAYHOP_5 = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASES_WITH_DOLLARS_AND_ZERO_BALANCE_PLAYHOP = 'yndx-purchases-with-dollars-5@yandex.ru'
PASSWORD_PURCHASES_WITH_DOLLARS_AND_ZERO_BALANCE_PLAYHOP = 'O1QsKz8lCBwPWzcCRQ=='


LOGIN_PURCHASES_PLAYHOP = 'games-test-purchases@yandex.ru'
PASSWORD_PURCHASES_PLAYHOP = 'Slppcgo8IFQOZgVdJwQY'

# логины ниже используем рандомно для тестов окна пополнения, пароль PASSWORD_PLAYHOP (пароль почты как PASSWORD)
XSOLLA_LOGINS_FOR_CURRENCY = [
    'yndx-games-autotests1@yandex.ru',
    'yndx-games-autotests2@yandex.ru',
    'yndx-games-autotests3@yandex.ru',
    'yndx-games-autotests4@yandex.ru',
    'yndx-games-autotests5@yandex.ru',
    'yndx-games-autotests6@yandex.ru',
    'yndx-games-autotests7@yandex.ru',
    'yndx-games-autotests21@yandex.ru',
    'yndx-games-autotests22@yandex.ru',
    'yndx-games-autotests23@yandex.ru',
    'yndx-games-autotests24@yandex.ru',
    'yndx-games-autotests26@yandex.ru',
    'yndx-games-autotests29@yandex.ru',
    'yndx-games-autotests30@yandex.ru',
    'yndx-games-autotests31@yandex.ru',
]

ADD_GAMES_USER_LOGIN_XSOLLA = 'yndx-games-add-games-xsolla@yandex.ru'
ADD_GAMES_USER_PASSWORD_XSOLLA = 'AWIzO0BlDgB7HXFJDDA='

# в учетке всегда достаточное количество карточек игр в блоке моих игр для появления карусели со стрелочками
XSOLLA_WITH_YOUR_GAMES_LOGIN = 'yndx-games-with-games@yandex.ru'
XSOLLA_WITH_YOUR_GAMES_PASS = 'O1QsKz8lCBw5aCQVFjEcYA=='

# логин используется только для full_buy покупок на тестинге/престейбле
XSOLLA_LOGIN_TEST_PURCHASES = 'yndx-games-purchases-test@ya.ru'  # аккаунт почты хранится в TUS
XSOLLA_PASSWORD_TEST_PURCHASES = 'PlAyOgsUEAspRTMDAXVVMj0FCjg='

# логин используется только для настроек в профиле
XSOLLA_LOGIN_SETTINGS = 'yndx-games-autotests-setting@yandex.ru'  # аккаунт почты хранится в TUS
XSOLLA_PASSWORD_SETTINGS = 'C343GVZ8KxcB'

XSOLLA_API_CLIENT_IDS = {
    ServiceNames.PLAYHOP: {
        'production': '4693',
        'prestable': '13502',
        'test': '3419',
    },
    ServiceNames.ALLWEBGAMES: {
        'production': '9652',
        'prestable': '9777',
        'test': '9643',
    },
    ServiceNames.WOWSPIELE: {
        'production': '10275',
        'prestable': '10271',
        'test': '10267',
    },
    ServiceNames.JUEGOCASA: {
        'production': '10273',
        'prestable': '10269',
        'test': '10264',
    },
}

# ========================================================================
# ========================================================================


# ===== BASIC ACCOUNTS =====

XSOLLA_DEFAULT_ACCOUNT = XsollaAccount(
    login=LOGIN_PLAYHOP,
    password=PASSWORD_PLAYHOP,
    username='Playhop Autotests',
)

# ===== PURCHASES ACCOUNTS =====

XSOLLA_SEXY_OFFER = XsollaAccount(
    login=LOGIN_SEXY_OFFER_PLAYHOP,
    password=PASSWORD_SEXY_OFFER_PLAYHOP,
)

XSOLLA_NULL_BALANCE = XsollaAccount(
    login=LOGIN_PLAYHOP_NULL,
    password=PASSWORD_PLAYHOP_NULL,
)

XSOLLA_PURCHASES = XsollaAccount(
    login=LOGIN_PURCHASES_PLAYHOP,
    password=PASSWORD_PURCHASES_PLAYHOP,
)

XSOLLA_PURCHASES_1 = XsollaAccount(
    login=LOGIN_PURCHASES_PLAYHOP_1,
    password=PASSWORD_PURCHASES_PLAYHOP_1,
)

XSOLLA_PURCHASES_2 = XsollaAccount(
    login=LOGIN_PURCHASES_2_PLAYHOP,
    password=PASSWORD_PURCHASES_2_PLAYHOP,
)

XSOLLA_PURCHASES_3 = XsollaAccount(
    login=LOGIN_PURCHASES_3_PLAYHOP,
    password=PASSWORD_PURCHASES_3_PLAYHOP,
)

XSOLLA_PURCHASES_4 = XsollaAccount(
    login=LOGIN_PURCHASES_4_PLAYHOP,
    password=PASSWORD_PURCHASES_4_PLAYHOP,
)

XSOLLA_PURCHASES_5_WITH_BALANCE = XsollaAccount(
    login=LOGIN_PURCHASES_WITH_BALANCE_5_PLAYHOP,
    password=PASSWORD_PURCHASES_WITH_BALANCE_5_PLAYHOP,
)

XSOLLA_PURCHASES_ZERO_BALANCE = XsollaAccount(
    login=LOGIN_PURCHASES_ZERO_BALANCE_PLAYHOP,
    password=PASSWORD_PURCHASES_ZERO_BALANCE_PLAYHOP,
)

XSOLLA_PURCHASES_ZERO_BALANCE_USD = XsollaAccount(
    login=LOGIN_PURCHASES_WITH_DOLLARS_AND_ZERO_BALANCE_PLAYHOP,
    password=PASSWORD_PURCHASES_WITH_DOLLARS_AND_ZERO_BALANCE_PLAYHOP,
)

XSOLLA_PURCHASES_USD_1 = XsollaAccount(
    login=LOGIN_PURCHASE_WITH_DOLLARS_PLAYHOP_1,
    password=PASSWORD_PURCHASE_WITH_DOLLARS_PLAYHOP_1,
)

XSOLLA_PURCHASES_USD_4 = XsollaAccount(
    login=LOGIN_PURCHASE_WITH_DOLLARS_PLAYHOP_4,
    password=PASSWORD_PURCHASE_WITH_DOLLARS_PLAYHOP_4,
)

XSOLLA_PURCHASES_USD_5_WITH_BALANCE = XsollaAccount(
    login=LOGIN_PURCHASES_WITH_DOLLARS_AND_BALANCE_PLAYHOP_5,
    password=PASSWORD_PURCHASES_WITH_DOLLARS_AND_BALANCE_PLAYHOP_5,
)

# логин используется только для full_buy покупок на тестинге/престейбле
XSOLLA_FULL_BUY_PURCHASES = XsollaAccount(
    login=XSOLLA_LOGIN_TEST_PURCHASES,
    password=XSOLLA_PASSWORD_TEST_PURCHASES,
)

XSOLLA_ACCOUNTS_FOR_CURRENCY = [
    XsollaAccount(login=login, password=PASSWORD_PLAYHOP) for login in XSOLLA_LOGINS_FOR_CURRENCY
]

XSOLLA_PURCHASE_6 = XsollaAccount(
    login='yndx-games-purchase-6@yandex.ru',
    password='O1QsKz8lCBwPWzcCRQ==',
)
XSOLLA_PURCHASE_USD_6 = XsollaAccount(
    login='yndx-purchase-with-dollars-6@yandex.ru',
    password='O1QsKz8lCBwPWzcCRQ==',
)
XSOLLA_PURCHASE_7 = XsollaAccount(
    login='yndx-games-purchase-7@yandex.ru',
    password='MEZuJVYnCUE8',
)
XSOLLA_PURCHASE_USD_7 = XsollaAccount(
    login='yndx-purchase-with-dollars-7@yandex.ru',
    password='TmNtDVYMUCos',
)

# ===== ACCOUNTS FOR MY GAMES =====

XSOLLA_WITH_GAMES = XsollaAccount(
    login=XSOLLA_WITH_YOUR_GAMES_LOGIN,
    password=XSOLLA_WITH_YOUR_GAMES_PASS,
)

XSOLLA_DELETE_GAMES = XsollaAccount(
    login=LOGIN_DELETE_MY_GAMES_PLAYHOP,
    password=PASSWORD_DELETE_MY_GAMES_PLAYHOP,
)

XSOLLA_ADD_GAMES = XsollaAccount(
    login=ADD_GAMES_USER_LOGIN_XSOLLA,
    password=ADD_GAMES_USER_PASSWORD_XSOLLA,
)

# ===== OTHER ACCOUNTS =====

# используется только для настроек в профиле
XSOLLA_SETTINGS = XsollaAccount(
    login=XSOLLA_LOGIN_SETTINGS,
    password=XSOLLA_PASSWORD_SETTINGS,
)
