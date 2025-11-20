from data.services_config_data import ServiceNames

PURCHASE_DIALOG_WARNING_NO_LOGIN = {
    'ru': 'Для совершения покупки необходимо авторизоваться',
    'en': 'Log in to complete your purchase',
    'ar': 'سجّل الدخول لتقوم بعملية الشراء',
    'de': 'Melden Sie sich an, um einen Kauf zu tätigen',
    'es': 'Inicia sesión para completar tu compra',
}

TOOLTIP_TEXT = {
    ServiceNames.YANDEX: {
        'ru': [
            'Рекомендуем такой пак',
            'Нажмите стрелку, чтобы перейти к оплате',
            'Покупать паки намного выгоднее: за каждый пак вы получаете бонусные яны!',
        ],
        'en': [
            'We recommend this pack',
            'Click the arrow to proceed to payment',
            'Save more when buying packages: each package brings you bonus yans!',
        ],
    },
    ServiceNames.PLAYHOP: {
        'en': [
            'We recommend this pack',
            'Click the arrow to proceed to payment',
            'Save more when buying packages: each package brings you bonus hops!',
        ],
    },
    ServiceNames.ALLWEBGAMES: {
        'en': [
            'We recommend this pack',
            'Click the arrow to proceed to payment',
            'Save more when buying packages: each package brings you bonus coins!',
        ],
    },
    ServiceNames.WOWSPIELE: {
        'de': [
            'Wir empfehlen dieses Pack',
            'Klicke auf den Pfeil, um zur Zahlung zu gelangen',
            'Der Kauf von Packs ist viel günstiger: für jedes Pack erhältst du Bonus-coins!',
        ],
    },
    ServiceNames.JUEGOCASA: {
        'es': [
            'Recomendamos este paquete',
            'Haga clic en la flecha para ir al proceso de pago',
            '¡Comprar paquetes es mucho más rentable: por cada paquete recibe un bonus de coin!',
        ],
    },
    ServiceNames.YANGO: {
        'en': [
            'We recommend this pack',
            'Click the arrow to proceed to payment',
            'Save more when buying packages: each package brings you bonus coins!',
        ],
    },
}

ERROR_TEXT = {
    ServiceNames.YANDEX: {
        'ru': [
            'Для совершения покупки необходимо авторизоваться',
            'Авторизоваться',
        ],
        'en': [
            'Log in to complete your purchase',
            'Log in',
        ],
        'ar': [
            'سجّل الدخول لتقوم بعملية الشراء',
            'تسجيل الدخول',
        ],
    },
    ServiceNames.PLAYHOP: {
        'en': [
            'Log in to complete your purchase',
            'Log in',
        ],
        'ar': [
            'سجّل الدخول لتقوم بعملية الشراء',
            'تسجيل الدخول',
        ],
    },
    ServiceNames.ALLWEBGAMES: {
        'en': [
            'Log in to complete your purchase',
            'Log in',
        ],
    },
    ServiceNames.WOWSPIELE: {
        'de': [
            'Melden Sie sich an, um einen Kauf zu tätigen',
            'Anmelden',
        ],
    },
    ServiceNames.JUEGOCASA: {
        'es': [
            'Inicia sesión para completar tu compra',
            'Iniciar sesión',
        ],
    },
    ServiceNames.YANGO: {
        'en': [
            'Log in to complete your purchase',
            'Log in',
        ],
    },
}
