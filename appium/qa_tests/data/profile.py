from data.services_config_data import ServiceNames

ADV_DISABLE_BLOCK_DESCRIPTION = {
    'ru': 'Войти в аккаунт и отключить рекламу во всех играх и каталоге',
    'en': 'Log in to your account and disable ads in all games and the catalog',
    'de': 'Melden Sie sich bei Ihrem Konto an und deaktivieren Sie Anzeigen in allen Spielen und im Katalog',
    'es': 'Inicie sesión en su cuenta y desactive los anuncios en todos los juegos y en el catálogo.',
}
ADV_ALREADY_DISABLED_BLOCK_TEXT_RU = 'Реклама появится через'
ADV_ALREADY_DISABLED_BLOCK_TEXT_EN = 'Ads will appear in'
EU_COUNTER_TEXT = {
    'en': 'Number of users per month (EU)',
    'ru': 'Количество пользователей в месяц (регион EU)',
    'de': 'Anzahl Benutzer*innen pro Monat (Region EU)',
    'es': 'Número de usuarios mensuales (UE)',
}
RECOVERY_CODE_COPIED_MESSAGE = {
    'ru': 'Код восстановления скопирован в буфер',
    'en': 'Recovery code copied to clipboard',
    'ar': 'تم نسخ رمز الاسترداد إلى الحافظة',
    'de': 'Der Wiederherstellungscode wurde in die Zwischenablage kopiert',
    'es': 'Código de recuperación copiado al portapapeles',
}
RECOVERY_CODE_SUCCESS_MESSAGE = {
    'ru': 'Данные восстановлены',
    'en': 'Data recovered',
    'ar': 'تم استرداد البيانات',
    'de': 'Daten wiederhergestellt',
    'es': 'Los datos han sido recuperados',
}
RECOVERY_CODE_FAILED_MESSAGE = {
    'ru': 'Введен неверный код или код уже был использован',
    'en': 'The code is invalid or has already been used',
    'ar': 'هذا الرمز غير صالح أو مستخدم',
    'de': 'Es wurde ein ungültiger Code eingegeben oder der Code wurde bereits verwendet',
    'es': 'Se ha introducido un código incorrecto o el código ya se ha utilizado',
}

LEGAL_INFO_TITLE_TEXT = {
    'ru': 'Юридическая информация',
    'en': 'Legal information',
    'de': 'Rechtliche Informationen',
    'es': 'Información legal',
}
LEGAL_PERMISSION_PERSONAL_DATA_TEXT = {
    ServiceNames.YANDEX: {
        'ru': 'Использовать фотографию и имя пользователя из Яндекс Игры',
        'en': 'Use a photo and username from Yandex Games',
    },
    ServiceNames.PLAYHOP: {
        'en': 'Use a photo and username from Playhop',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'Use a photo and username from AllWebGames',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Verwende ein Foto und einen Benutzernamen von WowSpiele',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Usa una foto y un nombre de usuario de JuegoCasa',
    },
    ServiceNames.YANGO: {
        'en': 'Use a photo and username from Yango Games',
    },
}
LEGAL_PERMISSION_PURCHASES_TEXT = {
    ServiceNames.YANDEX: {
        'ru': 'Разрешаю делиться с разработчиками игр данными о покупках с использованием янов',
        'en': 'I allow you to share data about purchases with game developers using yans',
    },
    ServiceNames.PLAYHOP: {
        'en': 'I allow you to share data about purchases with game developers using hops',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'I allow you to share data about purchases with game developers using coins',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Ich erlaube Ihnen, Daten über Käufe mit Spielentwicklern unter Verwendung von coins zu teilen',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Te permito compartir datos sobre compras con los desarrolladores de juegos usando coins',
    },
    ServiceNames.YANGO: {
        'en': 'I allow you to share data about purchases with game developers using coins',
    },
}
LEGAL_LINK_TEXT = {
    'ru': 'Используя сервис, вы соглашаетесь с условиями лицензионного соглашения',
    'en': 'By using the service, you agree to the terms license agreement',
    'de': 'Durch die Nutzung des Dienstes stimmen Sie den Bedingungen zu Lizenzvereinbarung',
    'es': 'Al utilizar el servicio, aceptas los términos acuerdo de licencia',
}
LEGAL_LINK_URL = {
    ServiceNames.YANDEX: '/legal/sublicense_users',
    ServiceNames.PLAYHOP: '/license',
    ServiceNames.ALLWEBGAMES: '/license',
    ServiceNames.WOWSPIELE: '/license',
    ServiceNames.JUEGOCASA: '/license',
    ServiceNames.YANGO: '/legal/games_license_users',
}

YOUR_GAME_BLOCK = {
    'ru': 'Мои игры',
    'en': 'My games',
    'de': 'Meine Spiele',
    'es': 'Mis juegos',
}

ADV_DISABLED_FOR_3_DAYS = 'Реклама появится через 3 дня'
