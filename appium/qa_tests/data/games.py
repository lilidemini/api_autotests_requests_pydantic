from data.services_config_data import ServiceNames

EXAMPLE_GAMES = {
    'ru': ['Ежики!', '1212!'],
    'en': ['Hedgies!', '1212!'],
    'de': ['Hedgies!', '1212!'],
    'es': ['Ericitos', '1212!'],
}
EXAMPLE_GAMES_WITH_ID = [
    {'game': 'Ежики!', 'id': '96967'},
    {'game': '1212!', 'id': '96458'},
    {'game': 'Bubble Around', 'id': '363315'},
    {'game': 'Block Puzzle', 'id': '329097'},
]
EXAMPLE_GAME_ALL_LANGS = 'Kitty Match'
EXAMPLE_GAME_MOBILE = '1212'
EXAMPLE_GAME_ID = 168687
EXAMPLE_DEVELOPERS = ['diy', 'Overmobile']
EXAMPLE_GAMES_FOR_BABIES = {
    'ru': ['In Short', 'Mosaic Puzzle Art'],
    'en': ['Mosaic Puzzle Art'],
    'de': ['Multiplications-Trainer'],
    'es': ['Entrenador de multiplicación'],
}

APP_ID_404_BY_RESTRICTIONS_RU = '149109'
APP_ID_404_BY_RESTRICTIONS_COM = '179343'

DELETED_APP_ID_404 = '167734'
HIDDEN_DUE_TO_LOCALIZATION_APP_ID = '96302'

GAMES_WITH_NOT_ACCEPTED_ES = 177678

TEST_GAME_ID = 153841
DESKTOP_GAME_ID = 98154
GAME_FOR_PREROLL_TEST_ID = 224727

GAME_1212_APP_ID = 96458
GAME_HEDGIES_APP_ID = 96967  # игра из списка disableForceAdvFullscreen, appset-722
GAME_COFFEE_ID = 279178  # игра с покупками (работает только в драфте)
GAME_WITH_YNDX_SDK_APP_ID = 362202
GAME_BATTLE_FOT_THE_GALAXY_APP_ID = 345996  # игра из списка disableForceAdvFullscreen, appset-722
GAME_WITH_YNDX_SDK_NOT_1212 = 394942
GAME_WITH_ALL_PLATFORMS = 204334  # игра поддерживает десктоп и тачи (обе ориентации)
GAME_FOR_KIDS = 210756
GAME_FOR_BABIES = 188211
GAME_TAP_WOOD_BLOCKS = 222031  # доступна в Gametok

GAME_V2_SDK = '257601'  # должна быть доступна и в Gametok
GAME_SDK_LOADER = '197952'  # должна быть доступна и в Gametok

FIRST_GAME_TO_DELETE = '180027'
SECOND_GAME_TO_DELETE = '96751'

CASINO_DISCLAIMER = {
    'ru': 'Игры из раздела «Казино» предназначены для игроков, достигших 18 лет, и носят исключительно развлекательный характер. Помните, что тут нет возможности выиграть деньги или другие ценные призы. Успех в играх из данной категории также не означает будущего успеха в азартных играх и играх на реальные деньги.',
    'en': 'Games in the «Casino» section are intended for use by those 18 or older and are for amusement purposes only. These games may include in-app purchases. Practice or success in «Casino» games does not imply future success at real money gambling and gaming.',
    'de': 'Die Spiele in der Kategorie "Casino" richten sich an erwachsene Spieler ab 18 Jahren und dienen ausschließlich zu Unterhaltungszwecken. Beachte, dass es keine Möglichkeit gibt, Geld oder andere wertvolle Preise zu gewinnen. Erfolge in den Spielen dieser Kategorie garantieren keine Gewinne oder Erfolge bei Glücksspielen oder anderen Spielen mit echtem Geldeinsatz.',
    'es': 'Los juegos de la sección "Casino" están destinados a personas mayores de 18 años y solo tienen fines de entretenimiento. Estos juegos pueden incluir compras dentro de la aplicación. La práctica o el éxito en los juegos de "Casino" no implica el éxito futuro en las apuestas y juegos de azar con dinero de verdad.',
}

RATING_BLOCK_DATA = {
    ServiceNames.YANDEX: {
        'ru': {'QUALITY': 'Рейтинг Яндекс Игр', 'RATING': 'Оценка игроков'},
        'en': {'QUALITY': 'Yandex Games rating', 'RATING': 'Players rating'},
    },
    ServiceNames.PLAYHOP: {
        'en': {'QUALITY': 'Playhop rating', 'RATING': 'Players rating'},
    },
    ServiceNames.ALLWEBGAMES: {
        'en': {'QUALITY': 'AllWebGames rating', 'RATING': 'Players rating'},
    },
    ServiceNames.JUEGOCASA: {
        'es': {'QUALITY': 'Valoración de JuegoCasa', 'RATING': 'Clasificación de jugadores'},
    },
    ServiceNames.WOWSPIELE: {
        'de': {'QUALITY': 'Bewertung WowSpiele', 'RATING': 'Spielerbewertung'},
    },
    ServiceNames.YANGO: {
        'en': {'QUALITY': 'Yango Games rating', 'RATING': 'Players rating'},
    },
}

# Замена двум константам выше, они остаются временно до переработки использующих их методов
GAME_RATING_TEXTS = {
    ServiceNames.YANDEX: {'QUALITY': 'Рейтинг Яндекс Игр', 'RATING': 'Оценка игроков'},
    'other': {'QUALITY': '{} rating', 'RATING': 'Players rating'},
}

CHANGE_BUTTON_TEXTS = {
    'ru': 'Изменить',
    'en': 'Edit',
    'de': 'Bearbeiten',
    'es': 'Editar',
}

DONE_BUTTON_TEXTS = {
    'ru': 'Готово',
    'en': 'Done',
    'de': 'Fertig',
    'es': 'Listo',
}

FRONTEND_SERVICE_REDIR_DATA = ['http_ref', 'same_block_index']

GAME_96458_DESCRIPTION_APP_PAGE = {
    ServiceNames.YANDEX: {
        'ru': 'Логическая игра 1212! - это современная альтернатива старому доброму тетрису, которая отлично потренирует Ваш мозг.\n\nПеретаскивайте элементы на поле, чтобы получались вертикальные и горизонтальные линии. Когда вы составите полную линию из одного края в другой, она исчезает. Чем больше линий вы удалите одновременно, тем больше очков получите!\nС помощью мигающих фигур можно удалять ненужные элементы на поле.\n\nСледите за тем, чтобы у вас оставалось достаточно места для новых фигур, иначе проиграете.\n\nПриятной вам игры!',
        'en': 'Logic game 1212! is a modern alternative to the good old Tetris, which will perfectly train your brain.\n\nDrag the elements onto the field to get vertical and horizontal lines. When you draw a complete line from one edge to the other, it disappears. The more lines you remove at the same time, the more points you will get!\nWith the help of flashing shapes, you can delete unnecessary elements on the field.\n\nMake sure that you have enough space for new pieces, otherwise you will lose.\n\nHave a nice game!',
    },
    ServiceNames.PLAYHOP: {
        'en': "1212! is a brand-new take on the timeless puzzle game Tetris. It's a fantastic way to exercise your mind and keep your brain sharp.\n\nThe objective of this game is simple: slide pieces together to create vertical or horizontal lines. When you successfully create a line from one side of the board to the other, it vanishes, and you earn points. The clever part? The more lines you remove at once, the more points you rack up!\n\nBut wait, there's more! You can also use special pieces with unique shapes to zap away any unwanted elements on the field.\n\nJust remember to leave some room for new pieces to land, or you'll be out. Good luck, and enjoy the game to the fullest!"
    },
}

GAME_96458_INSTRUCTION_APP_PAGE = {
    ServiceNames.YANDEX: {
        'ru': 'В этой игре вам нужно перемещать блоки на игровое поле, чтобы создать или уничтожить полные линии на экране, как вертикальные, так и горизонтальные.',
        'en': 'In this game, you need to move blocks onto the playing field to create or destroy complete lines on the screen, both vertical and horizontal.',
    },
    ServiceNames.PLAYHOP: {
        'en': 'The objective of this game is to position blocks on the playing area in a way that generates or breaks full horizontal and vertical lines on the display.'
    },
}

SIMILAR_GAMES_TITLE = {
    ServiceNames.YANDEX: {
        'ru': 'Похожие игры',
        'en': 'Similar games',
    },
    ServiceNames.PLAYHOP: {'en': 'Similar games'},
    ServiceNames.ALLWEBGAMES: {
        'en': 'Similar games',
    },
    ServiceNames.JUEGOCASA: {'es': 'Juegos similares'},
    ServiceNames.WOWSPIELE: {
        'de': 'Ähnliche Spiele',
    },
    ServiceNames.YANGO: {
        'en': 'Similar games',
    },
}

TITLE_TAGS_GAME_PAGE_1212 = {
    ServiceNames.YANDEX: {
        'ru': '1212! (от diy) - играть онлайн бесплатно на сервисе Яндекс',
        'en': '1212! (by diy) - play online for free on Yandex Games',
    },
    ServiceNames.PLAYHOP: {
        'en': '1212! (by diy): Play Online For Free On Playhop',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': '1212! (by diy): Play Online For Free On AllWebGames',
    },
    ServiceNames.JUEGOCASA: {
        'es': '1212! (de diy) - Juega Online Gratis | JuegoCasa',
    },
    ServiceNames.WOWSPIELE: {
        'de': '1212! (von diy) - Kostenlos Spielen | WowSpiele',
    },
    ServiceNames.YANGO: {
        'en': '1212! (by diy): Play Online For Free On Yango Games',
    },
}

SEO_DESCRIPTION_GAME_PAGE_1212 = {
    ServiceNames.YANDEX: {
        'ru': 'Играйте в 1212! онлайн бесплатно на сервисе Яндекс Игры. Наслаждайтесь игрой 1212! (от diy) на мобильном устройстве или компьютере. Без скачиваний и установок!',
        'en': 'Play 1212! online for free on Yandex Games. Enjoy playing 1212! (by diy) on mobile or desktop. No download or installation required!',
    },
    ServiceNames.PLAYHOP: {
        'en': 'Play 1212! online for free on Playhop. Have a blast playing 1212! from your phone or computer. No registration or downloads required!',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'Play 1212! online for free on AllWebGames without any downloads or sign-ups. Enjoy it on your phone or computer anytime!',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Juega gratis a 1212! en JuegoCasa, directamente online, sin descargas ni registro, ¡disponible en móvil y PC!',
    },
    ServiceNames.WOWSPIELE: {
        'de': '1212! kostenlos spielen auf WowSpiele, direkt online und ohne Download oder Anmeldung, nutzbar auf Handy und Computer!',
    },
    ServiceNames.YANGO: {
        'en': 'Play 1212! online for free on Yango Games without any downloads or sign-ups. Enjoy it on your phone or computer anytime!',
    },
}

SEO_TITLE_GAME_PAGE_1212 = '1212!'

LANGS_FOR_CHECK_DIR = {
    ServiceNames.PLAYHOP: 'ru',
    ServiceNames.ALLWEBGAMES: 'ar',
}
