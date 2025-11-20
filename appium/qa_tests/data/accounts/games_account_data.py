from data.accounts.base_accounts_data import YandexAccount

LOGIN = 'games.autotests'
LOGIN_LEADERBOARD = 'yndx-games-autotests27'
LOGIN_USD = 'games.autotests.usd'
LOGIN_EUR = 'games.autotests.eur'

PASSWORD = 'PlM6cj8mLlQ5XhddDWx3'
USERNAME = 'Games Autotests'
USERNAME_LEADERBOARD = 'Иван Автотесты'
EMAIL = 'gamesautotests@yandex.ru'

LOGIN_PURCHASES = 'games-test-purchases'
PASSWORD_PURCHASES = 'Slppcgo8IFQOZgVdJwQY'

# only prod env:
LOGIN_PURCHASES_1 = 'yndx-games-purchases-01'
PASSWORD_PURCHASES_1 = 'HVAsbkplVEt5CSIFFjdFICEMFXRy'
LOGIN_PURCHASES_2 = 'yndx-games-purchases-02'
PASSWORD_PURCHASES_2 = 'HVAsbkplVEt5CSIFFjdFICEMFXRx'
LOGIN_PURCHASES_3 = 'yndx-games-purchases-03'
PASSWORD_PURCHASES_3 = 'HVAsbkplVEt5CSIFFjdFICEMFXRw'
LOGIN_PURCHASES_4 = 'yndx-games-purchases-04'
PASSWORD_PURCHASES_4 = 'HVAsbkplVEt5CSIFFjdFICEMFXR3'

LOGIN_PURCHASES_WITH_BALANCE_5 = 'yndx-games-purchase-5'
PASSWORD_PURCHASES_WITH_BALANCE_5 = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASES_ZERO_BALANCE = 'yndx-games-purchases-5'
PASSWORD_PURCHASES_ZERO_BALANCE = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASE_WITH_DOLLARS_1 = 'yndx-purchase-with-dollars'
PASSWORD_PURCHASE_WITH_DOLLARS_1 = 'HVAsbko0EAoiXScCBzxMMjcaS20='
LOGIN_PURCHASE_WITH_DOLLARS_4 = 'yndx-purchase-with-dollars-4'
PASSWORD_PURCHASE_WITH_DOLLARS_4 = 'HVAsbkowAAo+XiIFFjdFICEMFXR3'
LOGIN_PURCHASES_WITH_DOLLARS_AND_BALANCE_5 = 'yndx-purchase-with-dollars-5'
PASSWORD_PURCHASES_WITH_DOLLARS_AND_BALANCE_5 = 'O1QsKz8lCBwPWzcCRQ=='

LOGIN_PURCHASES_ZERO_BALANCE_USD = 'yndx-purchases-with-dollars-5'
PASSWORD_PURCHASES_ZERO_BALANCE_USD = 'O1QsKz8lCBwPWzcCRQ=='

ACCOUNT_WITHOUT_ADS = 'yndx-games-without-ads'
ACCOUNT_WITHOUT_ADS_PASS = 'O1QsKz8lCBw5aCQVFjEcYA=='

YNDX_NO_YANS_LOGIN = 'yndx-games-autotests-no-yans'
YNDX_NO_YANS_PASS = 'NF83GTAiD0h4HnMd'

# аккаунты для секси-оффера (не делайте на них покупки пожалуйста!)
LOGIN_SEXY_OFFER = 'yndx-user-sexy-offer'
PASSWORD_SEXY_OFFER = 'O1QsKz8lCBwPWzcCRQ=='

YNDX_GAMES_WITH_YOUR_GAMES_LOGIN = 'yndx-games-with-games'
YNDX_GAMES_WITH_YOUR_GAMES_PASS = 'O1QsKz8lCBw5aCQVFjEcYA=='

# логин используется только для full_buy покупок на тестинге/престейбле
LOGIN_TEST_PURCHASES = 'yndx-games-purchases-test'
PASSWORD_TEST_PURCHASES = 'PlAyOgsUEAspRTMDAXU='

# логины ниже используем рандомно для тестов окна пополнения, пароль PASSWORD
YNDX_LOGINS_FOR_CURRENCY = [
    'yndx-games-autotests1',
    'yndx-games-autotests2',
    'yndx-games-autotests3',
    'yndx-games-autotests4',
    'yndx-games-autotests5',
    'yndx-games-autotests6',
    'yndx-games-autotests8',
    'yndx-games-autotests9',
    'yndx-games-autotests10',
    'yndx-games-autotests11',
    'yndx-games-autotests12',
    'yndx-games-autotests13',
    'yndx-games-autotests14',
    'yndx-games-autotests15',
    'yndx-games-autotests16',
    'yndx-games-autotests18',
    'yndx-games-autotests19',
    'yndx-games-autotests20',
    'yndx-games-autotests24',
    'yndx-games-autotests25',
    'yndx-games-autotests26',
    'yndx-games-autotests29',
    'yndx-games-autotests30',
    'yndx-games-autotests31',
]

YNDX_ACCOUNT_WITH_EVENTS_LOGIN = 'yndx-games-autotests-events'
YNDX_ACCOUNT_WITH_EVENTS_PASSWORD = 'PlM6cj8mLlQ5XhddDWx3'

# ========================================================================
# ========================================================================


# ===== BASIC ACCOUNTS =====

YNDX_DEFAULT_ACCOUNT = YandexAccount(
    login='yndx-games-autotests',
    email='yndx-games-autotests@yandex.ru',
    password=PASSWORD,
    username=USERNAME,
    is_tus2=True,
    uid_test=4140245057,
    uid_prod=2261951986,
)

YNDX_LEADERBOARD_ACCOUNT = YandexAccount(
    login=LOGIN_LEADERBOARD,
    password=PASSWORD,
    username=USERNAME_LEADERBOARD,
)

YNDX_USD_ACCOUNT = YandexAccount(
    login=LOGIN_USD,
    password=PASSWORD,
)

YNDX_EUR_ACCOUNT = YandexAccount(
    login=LOGIN_EUR,
    password=PASSWORD,
)

# ===== PURCHASES ACCOUNTS =====

YNDX_PURCHASES = YandexAccount(
    login=LOGIN_PURCHASES,
    password=PASSWORD_PURCHASES,
)

YNDX_PURCHASES_1 = YandexAccount(
    login=LOGIN_PURCHASES_1,
    password=PASSWORD_PURCHASES_1,
)

YNDX_PURCHASES_2 = YandexAccount(
    login=LOGIN_PURCHASES_2,
    password=PASSWORD_PURCHASES_2,
)

YNDX_PURCHASES_3 = YandexAccount(
    login=LOGIN_PURCHASES_3,
    password=PASSWORD_PURCHASES_3,
)

YNDX_PURCHASES_4 = YandexAccount(
    login=LOGIN_PURCHASES_4,
    password=PASSWORD_PURCHASES_4,
)

YNDX_PURCHASES_5_WITH_BALANCE = YandexAccount(
    login=LOGIN_PURCHASES_WITH_BALANCE_5,
    password=PASSWORD_PURCHASES_WITH_BALANCE_5,
)

YNDX_PURCHASES_ZERO_BALANCE = YandexAccount(
    login=LOGIN_PURCHASES_ZERO_BALANCE,
    password=PASSWORD_PURCHASES_ZERO_BALANCE,
)

YNDX_PURCHASES_USD_1 = YandexAccount(
    login=LOGIN_PURCHASE_WITH_DOLLARS_1,
    password=PASSWORD_PURCHASE_WITH_DOLLARS_1,
)

YNDX_PURCHASES_USD_4 = YandexAccount(
    login=LOGIN_PURCHASE_WITH_DOLLARS_4,
    password=PASSWORD_PURCHASE_WITH_DOLLARS_4,
)

YNDX_PURCHASES_USD_5_WITH_BALANCE = YandexAccount(
    login=LOGIN_PURCHASES_WITH_DOLLARS_AND_BALANCE_5,
    password=PASSWORD_PURCHASES_WITH_DOLLARS_AND_BALANCE_5,
)

YNDX_PURCHASES_ZERO_BALANCE_USD = YandexAccount(
    login=LOGIN_PURCHASES_ZERO_BALANCE_USD,
    password=PASSWORD_PURCHASES_ZERO_BALANCE_USD,
)

YNDX_NO_YANS = YandexAccount(
    login=YNDX_NO_YANS_LOGIN,
    password=YNDX_NO_YANS_PASS,
)

# Аккаунт используется только для full_buy покупок на тестинге/престейбле
YNDX_FULL_BUY_PURCHASES = YandexAccount(
    login=LOGIN_TEST_PURCHASES,
    password=PASSWORD_TEST_PURCHASES,
)

YNDX_ACCOUNTS_FOR_CURRENCY = [YandexAccount(login=login, password=PASSWORD) for login in YNDX_LOGINS_FOR_CURRENCY]

YNDX_SEXY_OFFER = YandexAccount(login=LOGIN_SEXY_OFFER, password=PASSWORD_SEXY_OFFER)

YNDX_PURCHASES_6_FULL_BUY = YandexAccount(
    login='yndx-games-purchase-6',
    password='O1QsKz8lCBwPWzcCRQ==',
)
YNDX_PURCHASES_6_USD_FULL_BUY = YandexAccount(
    login='yndx-purchase-with-dollars-6',
    password='O1QsKz8lCBwPWzcCRQ==',
)
YNDX_PURCHASES_7_FULL_BUY = YandexAccount(
    login='yndx-games-purchase-7',
    password='MEZuJVYnCUE8',
)
YNDX_PURCHASES_7_USD_FULL_BUY = YandexAccount(
    login='yndx-purchase-with-dollars-7',
    password='TmNtDVYMUCos',
)

# ===== ACCOUNTS FOR MY GAMES =====

YNDX_WITH_GAMES = YandexAccount(
    login=YNDX_GAMES_WITH_YOUR_GAMES_LOGIN,
    password=YNDX_GAMES_WITH_YOUR_GAMES_PASS,
)

# ===== OTHER ACCOUNTS =====

YNDX_WITHOUT_ADS = YandexAccount(
    login=ACCOUNT_WITHOUT_ADS,
    password=ACCOUNT_WITHOUT_ADS_PASS,
)

YNDX_WITH_EVENTS = YandexAccount(
    login=YNDX_ACCOUNT_WITH_EVENTS_LOGIN,
    password=YNDX_ACCOUNT_WITH_EVENTS_PASSWORD,
)

# ===== SEPARATE DATA =====
DEFAULT_CURRENCY_EMAIL = 'games.autotests@yandex.ru'
