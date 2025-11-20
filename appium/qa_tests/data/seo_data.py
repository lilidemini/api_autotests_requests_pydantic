from data.services_config_data import ServiceNames

SEO_URL_PARAMS_FOR_LOCALES = {
    'ru': {},
    'en': {'params': {'lang': 'en'}},
    'ar': {'params': {'lang': 'ar'}, 'straight': True},
    'tr': {'params': {'lang': 'tr'}, 'straight': True},
    'de': {'params': {'lang': 'de'}},
    'es': {'params': {'lang': 'es'}},
}

PAGE_LOCALE = {
    'ru': 'Страница',
    'en': 'Page',
    'ar': 'صفحة',
    'de': 'Seite',
    'es': 'Página',
}
PAGINATION_CATEGORIES = ['category/arcade', 'tag/tag_500']

CASUAL_CATEGORY_PAGE_DESCRIPTION = {
    ServiceNames.YANDEX: {
        'ru': [
            'Все категории\nКазуальные\nКазуальные игры\nЧто такое казуальные игры?\nИграйте в лучшие онлайн Казуальные игры бесплатно на Яндекс Игры. Наслаждайтесь игрой в Казуальные игры на мобильном устройстве или компьютере. Без скачиваний и установок!\nКак играть в казуальные игры?\nВыбирайте любую из наших бесплатных казуальных онлайн-игр и наслаждайтесь! Вы научитесь играть прямо в процессе: у казуальных игр довольно простые правила и относительно короткие игровые сессии, поэтому вам не придется тратить часы на выполнение одной миссии. Копайте глубже — мы знаем, что вам будет очень весело!\nМногопользовательские казуальные игры\nБольшое количество наших бесплатных игр в жанре казуальные игры доступны в многопользовательском режиме, что добавляет еще больше азарта игровому процессу. Вы можете играть с людьми, которых уже знаете, или с незнакомым человеком. Поехали!\nСамые популярные казуальные игры\nСамыми популярными бесплатными онлайн казуальные игры играми являются',
            'Сможете ли вы играть в казуальные игры со своими друзьями?\nНаслаждайтесь нашими бесплатными онлайн-играми в одиночку или с друзьями по всему миру. Клавиши сами себя не нажмут, так чего же вы ждете?'
        ],
        'en': [
            'All categories\nCasual\nCasual Games\nWhat is casual games?\nPlay the best online Casual Games for free on Yandex Games. Enjoy playing Casual Games on mobile or desktop. No download or installation required!\nHow Do You Play casual games?\nChoose any of our free online casual games, sit back, and enjoy! We have a multitude of casual game subgenres to choose from no matter your preference. With these online games, you don’t need to be a pro since every casual game is self-explanatory – you will pick it up very quickly as you go along. Normally, online casual games involve pretty simple rules and relatively short gaming sessions, so you don’t need to spend hours upon hours completing one long mission. Dig in – we know you’ll have lots of fun!\nMultiplayer casual games\nMost of our free casual games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated casual games\nThe top rated free online casual games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play casual games With Your Friends?\nAbsolutely – you should! Most of our casual games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.PLAYHOP: {
        'en': [
            'All categories\nCasual\nCasual Games\nWhat is casual games?\nPlay the best online Casual Games for free on Playhop. Enjoy playing Casual Games on mobile or desktop. No download or installation required!\nCasual games — how do you play?\nWith casual games, you don’t have to spend a lot of time understanding the rules. Everything is clear in less than a minute! Each title is unique, but mobile online games like these don’t take a lot of time or effort to beat. That’s what makes them so cool! You can play them on your way somewhere or while waiting in line. Games can be opened from any device, be it a smartphone, tablet, laptop, or desktop, and some can even be played with friends.\nMultiplayer casual games\nWe can’t decide what the best option is: playing free online games with your friends or someone totally new. However, our multiplayer mode lets you try both. It’s easy — no downloads since it’s free and onlinе!\nWhat are the best top-rated and free online casual games?\nNo more words — here are the top-rated casual games:',
            'You can play them online for free with no downloads required. If you’re looking for a one-of-a-kind video game, check out our rankings. You’ll definitely find something to play on your laptop, desktop, tablet, or smartphone.\nI want to play free online games with my friends. Can I?\nAbsolutely — you should! Most of our casual games can be enjoyed alone or with your friends. You can play with your favorite people right next door or new pals all the way across the globe. And those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.ALLWEBGAMES: {
        'en': [
            'All categories\nCasual\nCasual Games\nWhat is casual games?\nCheck out AllWebGames to play the best free Casual Games. Mobile and desktop versions available! No downloads necessary!\nHow Do You Play casual games?\nChoose any of our free online casual games, sit back, and enjoy! We have a multitude of casual game subgenres to choose from no matter your preference. With these online games, you don’t need to be a pro since every casual game is self-explanatory – you will pick it up very quickly as you go along. Normally, online casual games involve pretty simple rules and relatively short gaming sessions, so you don’t need to spend hours upon hours completing one long mission. Dig in – we know you’ll have lots of fun!\nMultiplayer casual games\nMost of our free casual games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated casual games\nThe top rated free online casual games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play casual games With Your Friends?\nAbsolutely – you should! Most of our casual games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.WOWSPIELE: {
        'de': [
            'Alle Kategorien\nFreizeit\nFreizeit Spiele\nWas ist Freizeit spiele?\nFreizeit Spiele kostenlos spielen – finde deinen Favoriten und spiele direkt online auf WowSpiele, ganz ohne Anmeldung!\nWie spielt man Freizeit spiele?\nWählen Sie eines unserer kostenlosen Online-Casual-Games aus, lehnen Sie sich zurück und genießen Sie! Wir haben eine Vielzahl von Casual-Game-Subgenres zur Auswahl, unabhängig von Ihren Vorlieben. Bei diesen Online-Spielen müssen Sie kein Profi sein, da jedes Casual-Game selbsterklärend ist – Sie werden es beim Spielen sehr schnell lernen. Normalerweise beinhalten Online-Casual-Games ziemlich einfache Regeln und relativ kurze Spielsitzungen, sodass Sie nicht stundenlang damit verbringen müssen, eine lange Mission zu absolvieren. Legen Sie los – wir wissen, dass Sie viel Spaß haben werden!\nMehrspieler Freizeit spiele\nDie meisten unserer kostenlosen Freizeit spiele sind im Multiplayer-Modus verfügbar, was dem Spielerlebnis noch mehr Spannung verleiht. Sie können mit Leuten spielen, die Sie bereits kennen, oder mit völlig neuen – ganz wie Sie möchten! Los geht\'s!\nTop bewertet Freizeit spiele\nDie besten kostenlosen Online-Spiele für Freizeit spiele sind',
            'Sie suchen das beste Videospiel? Unsere Bewertungen kostenloser Spiele können Ihnen bei der Auswahl Ihres Online-Spiels helfen\nKannst du Freizeit spiele mit deinen Freunden spielen?\nAbsolut – das solltest du! Die meisten unserer Freizeit spiele können allein oder mit Freunden genossen werden! Du kannst mit deinen Lieblingsmenschen nebenan oder mit neuen Freunden auf der anderen Seite der Welt spielen. Diese Tasten drücken sich nicht von selbst, also worauf wartest du?'
        ],
    },
    ServiceNames.JUEGOCASA: {
        'es': [
            'Todas las categorías\nCasual\nJuegos de Casual\n¿Qué es juegos de casual?\nJuega gratis a Juegos de Casual: explora tus juegos preferidos y juega en línea en JuegoCasa, ¡sin necesidad de registro!\n¿Cómo se juega a juegos de casual?\nElige cualquiera de nuestros juegos casuales online gratuitos, siéntate y disfruta. ¡Tenemos una multitud de subgéneros de juegos casuales para elegir sin importar tu preferencia! Con estos juegos online, no necesitas ser un profesional ya que cada juego casual es autoexplicativo; lo aprenderás muy rápido mientras juegas. Normalmente, los juegos casuales online implican reglas bastante simples y sesiones de juego relativamente cortas, así que no necesitas pasar horas y horas completando una misión larga. ¡Adelante, sabemos que te divertirás mucho!\nMultijugador juegos de casual\nLa mayoría de nuestros juegos de casual gratuitos están disponibles en modo multijugador, lo que añade aún más emoción a la experiencia de juego. Puedes jugar con personas que ya conoces o con alguien totalmente nuevo: ¡tú decides! ¡Vamos allá!\nMás valorados juegos de casual\nLos mejores juegos gratuitos en línea de juegos de casual son',
            '¿Busca el mejor videojuego? Nuestras clasificaciones de juegos gratuitos pueden ayudarle a elegir su juego en línea\n¿Puedes jugar a juegos de casual con tus amigos?\n¡Por supuesto que sí! La mayoría de nuestros juegos de casual pueden disfrutarse solo o con amigos. Puedes jugar con tus personas favoritas muy cerca o con nuevos amigos al otro lado del mundo. Esas teclas no se van a pulsar solas, así que ¿a qué esperas?'
        ],
    },
    ServiceNames.YANGO: {
        'en': [
            'All categories\nCasual\nCasual Games\nWhat is casual games?\nPlay the best online Casual Games for free on Yango Games. Enjoy playing Casual Games on mobile or desktop. No download or installation required!\nHow Do You Play casual games?\nChoose any of our free online casual games, sit back, and enjoy! We have a multitude of casual game subgenres to choose from no matter your preference. With these online games, you don’t need to be a pro since every casual game is self-explanatory – you will pick it up very quickly as you go along. Normally, online casual games involve pretty simple rules and relatively short gaming sessions, so you don’t need to spend hours upon hours completing one long mission. Dig in – we know you’ll have lots of fun!\nMultiplayer casual games\nMost of our free casual games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated casual games\nThe top rated free online casual games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play casual games With Your Friends?\nAbsolutely – you should! Most of our casual games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
}

ATTENTION_TAG_PAGE_DESCRIPTION = {
    ServiceNames.YANDEX: {
        'ru': [
            'Все теги\nна внимание\nИгры на внимание\nЧто такое игры на внимание?\nИграйте в лучшие онлайн Игры на внимание бесплатно на Яндекс Игры. Наслаждайтесь игрой в Игры на внимание на мобильном устройстве или компьютере. Без скачиваний и установок!\nКак играть в игры на внимание?\nБесплатно и без регистрации вам доступны десятки игр, чтобы прокачать внимательность и хорошо провести свободное время. Получаете не только эндорфины, но развиваете свою реакцию и ловкость.\nМногопользовательские игры на внимание\nБольшое количество наших бесплатных игр в жанре игры на внимание доступны в многопользовательском режиме, что добавляет еще больше азарта игровому процессу. Вы можете играть с людьми, которых уже знаете, или с незнакомым человеком. Поехали!\nСамые популярные игры на внимание\nСамыми популярными бесплатными онлайн игры на внимание играми являются',
            'Сможете ли вы играть в игры на внимание со своими друзьями?\nНаслаждайтесь нашими бесплатными онлайн-играми в одиночку или с друзьями по всему миру. Клавиши сами себя не нажмут, так чего же вы ждете?'
        ],
        'en': [
            'All tags\nattention\nAttention Games\nWhat is attention games?\nPlay the best online Attention Games for free on Yandex Games. Enjoy playing Attention Games on mobile or desktop. No download or installation required!\nHow Do You Play attention games?\nDozens of games are available to you for free and without registration to pump up your attentiveness and have a good free time. You get not only endorphins, but also develop your reaction and dexterity.\nMultiplayer attention games\nMost of our free attention games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated attention games\nThe top rated free online attention games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play attention games With Your Friends?\nAbsolutely – you should! Most of our attention games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.PLAYHOP: {
        'en': [
            'All tags\nattention\nAttention Games\nWhat is attention games?\nPlay the best online Attention Games for free on Playhop. Enjoy playing Attention Games on mobile or desktop. No download or installation required!\nAttention games — how do you play?\nDozens of games are available to you for free and without registration to pump up your attentiveness and have a good free time. You get not only endorphins, but also develop your reaction and dexterity.\nMultiplayer attention games\nWe can’t decide what the best option is: playing free online games with your friends or someone totally new. However, our multiplayer mode lets you try both. It’s easy — no downloads since it’s free and onlinе!\nWhat are the best top-rated and free online attention games?\nNo more words — here are the top-rated attention games',
            'You can play them online for free with no downloads required. If you’re looking for a one-of-a-kind video game, check out our rankings. You’ll definitely find something to play on your laptop, desktop, tablet, or smartphone.\nI want to play free online games with my friends. Can I?\nAbsolutely — you should! Most of our attention games can be enjoyed alone or with your friends. You can play with your favorite people right next door or new pals all the way across the globe. And those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.ALLWEBGAMES: {
        'en': [
            'All tags\nattention\nAttention Games\nWhat is attention games?\nCheck out AllWebGames to play the best free Attention Games. Mobile and desktop versions available! No downloads necessary!\nHow Do You Play attention games?\nDozens of games are available to you for free and without registration to pump up your attentiveness and have a good free time. You get not only endorphins, but also develop your reaction and dexterity.\nMultiplayer attention games\nMost of our free attention games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated attention games\nThe top rated free online attention games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play attention games With Your Friends?\nAbsolutely – you should! Most of our attention games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
    ServiceNames.WOWSPIELE: {
        'de': [
            'Alle Tags\nAufmerksamkeit\nAufmerksamkeit Spiele\nWas ist Aufmerksamkeit spiele?\nAufmerksamkeit Spiele kostenlos spielen – finde deinen Favoriten und spiele direkt online auf WowSpiele, ganz ohne Anmeldung!\nWie spielt man Aufmerksamkeit spiele?\nDutzende von Spielen stehen Ihnen kostenlos und ohne Registrierung zur Verfügung, um Ihre Aufmerksamkeit zu steigern und eine gute Freizeit zu verbringen. Sie erhalten nicht nur Endorphine, sondern trainieren auch Ihre Reaktion und Geschicklichkeit.\nMehrspieler Aufmerksamkeit spiele\nDie meisten unserer kostenlosen Aufmerksamkeit spiele sind im Multiplayer-Modus verfügbar, was dem Spielerlebnis noch mehr Spannung verleiht. Sie können mit Leuten spielen, die Sie bereits kennen, oder mit völlig neuen – ganz wie Sie möchten! Los geht\'s!\nTop bewertet Aufmerksamkeit spiele\nDie besten kostenlosen Online-Spiele für Aufmerksamkeit spiele sind',
            'Sie suchen das beste Videospiel? Unsere Bewertungen kostenloser Spiele können Ihnen bei der Auswahl Ihres Online-Spiels helfen\nKannst du Aufmerksamkeit spiele mit deinen Freunden spielen?\nAbsolut – das solltest du! Die meisten unserer Aufmerksamkeit spiele können allein oder mit Freunden genossen werden! Du kannst mit deinen Lieblingsmenschen nebenan oder mit neuen Freunden auf der anderen Seite der Welt spielen. Diese Tasten drücken sich nicht von selbst, also worauf wartest du?'
        ],
    },
    ServiceNames.JUEGOCASA: {
        'es': [
            'Todas las etiquetas\nAtención\nJuegos Atención\n¿Qué es juegos atención?\nJuega gratis a Juegos Atención: explora tus juegos preferidos y juega en línea en JuegoCasa, ¡sin necesidad de registro!\n¿Cómo se juega a juegos atención?\nDecenas de juegos están disponibles para ti de forma gratuita y sin registro para aumentar tu atención y pasar un buen rato de ocio. No solo obtendrás endorfinas, sino que también desarrollarás tu reacción y destreza.\nMultijugador juegos atención\nLa mayoría de nuestros juegos atención gratuitos están disponibles en modo multijugador, lo que añade aún más emoción a la experiencia de juego. Puedes jugar con personas que ya conoces o con alguien totalmente nuevo: ¡tú decides! ¡Vamos allá!\nMás valorados juegos atención\nLos mejores juegos gratuitos en línea de juegos atención son',
            '¿Busca el mejor videojuego? Nuestras clasificaciones de juegos gratuitos pueden ayudarle a elegir su juego en línea\n¿Puedes jugar a juegos atención con tus amigos?\n¡Por supuesto que sí! La mayoría de nuestros juegos atención pueden disfrutarse solo o con amigos. Puedes jugar con tus personas favoritas muy cerca o con nuevos amigos al otro lado del mundo. Esas teclas no se van a pulsar solas, así que ¿a qué esperas?'
        ],
    },
    ServiceNames.YANGO: {
        'en': [
            'All tags\nattention\nAttention Games\nWhat is attention games?\nPlay the best online Attention Games for free on Yango Games. Enjoy playing Attention Games on mobile or desktop. No download or installation required!\nHow Do You Play attention games?\nDozens of games are available to you for free and without registration to pump up your attentiveness and have a good free time. You get not only endorphins, but also develop your reaction and dexterity.\nMultiplayer attention games\nMost of our free attention games are available in multiplayer mode, which adds even more excitement to the gaming experience. You can play with people you already know or someone totally new – it’s up to you! Let’s go!\nTop rated attention games\nThe top rated free online attention games games are',
            'Looking for the best video game? Our rankings of free games can help inform your online play\nCan You Play attention games With Your Friends?\nAbsolutely – you should! Most of our attention games can be enjoyed alone or with your friends! You can play with your favourite people right next door or new pals all the way across the globe. Those keys aren’t going to press themselves, so what are you waiting for?'
        ],
    },
}

HUB_CATEGORY_PAGE_TITLE = {
    ServiceNames.YANDEX: {
        'ru': 'Все категории | Яндекс\u00a0Игры',
        'en': 'All Categories | Yandex Games',
    },
    ServiceNames.PLAYHOP: {
        'en': 'All Categories on Playhop',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'All Categories on AllWebGames',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Alle Kategorien auf WowSpiele',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Todas las categorías en JuegoCasa',
    },
    ServiceNames.YANGO: {
        'en': 'All Categories on Yango Games',
    },
}

HUB_CATEGORY_PAGE_HEADER = {
    ServiceNames.YANDEX: {
        'ru': 'Все категории',
        'en': 'All categories',
    },
    ServiceNames.PLAYHOP: {
        'en': 'All categories',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'All categories',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Alle Kategorien',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Todas las categorías',
    },
    ServiceNames.YANGO: {
        'en': 'All categories',
    },
}

HUB_CATEGORY_PAGE_META_DESCRIPTION = {
    ServiceNames.YANDEX: {
        'ru': 'Откройте для себя лучший выбор игр просматривая категории на Яндекс Игры. Играйте в свои любимые игры сразу, без необходимости загрузки.',
        'en': 'Discover the finest game selections by exploring categories on Yandex Games. Play your favorite games instantly, without any downloads required.',
    },
    ServiceNames.PLAYHOP: {
        'en': 'All categories on Playhop. Play the best online games for free.',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'All categories on AllWebGames. Play the best online games for free.',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Alle Kategorien auf WowSpiele. Spiele kostenlos die besten Online-Spiele.',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Todas las categorías en JuegoCasa. Juega a los mejores juegos en línea gratis.',
    },
    ServiceNames.YANGO: {
        'en': 'All categories on Yango Games. Play the best online games for free.',
    },
}

META_HEADER_ON_MAIN_PAGE = {
    'fr': 'Jeux Gratuits En Ligne',
}

META_TITLE_ON_MAIN_PAGE = {'fr': 'Jeux Gratuits - Jouez À Des Jeux En Ligne Gratuitement Sur Playhop.com'}

META_DESCRIPTION_ON_MAIN_PAGE = {
    'fr': 'Jouez à des jeux gratuits en ligne sur Playhop! Nous avons les meilleurs jeux en ligne gratuits pour jouer sur portable ou ordinateur. Nous ajoutons quotidiennement de nouveaux jeux pour votre plus grand plaisir!',
}

META_HEADER_ON_POPULAR_CATEGORY_PAGE = {
    ServiceNames.YANDEX: {
        'ru': 'Популярные',
        'en': 'Popular',
    },
    ServiceNames.PLAYHOP: {
        'en': 'Popular Games',
        'fr': 'Populaires jeux',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'Popular',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Beliebt',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Popular',
    },
    ServiceNames.YANGO: {
        'en': 'Popular',
    },
}

META_TITLE_ON_POPULAR_CATEGORY_PAGE = {
    'fr': 'Populaires jeux En Ligne: Jouez Gratuitement Sur Playhop',
}

META_DESCRIPTION_ON_POPULAR_CATEGORY_PAGE = {
    'fr': 'Jouez gratuitement au meilleur Populaires jeux en ligne sur Playhop. Profitez de jouer à Populaires jeux sur mobile ou ordinateur. Aucun téléchargement ni installation requis !',
}

META_HEADER_ON_TAG_PAGE = {
    'fr': 'Voiture jeux',
}

META_TITLE_ON_TAG_PAGE = {
    'fr': 'Voiture jeux En Ligne: Jouez Gratuitement Sur Playhop',
}

META_DESCRIPTION_ON_TAG_PAGE = {
    ServiceNames.YANDEX: {
        'ru': 'Найдите лучшие подборки игр в тегах на сервисе Яндекс Игры. Играйте в свои любимые игры без скачивания.',
        'en': 'Find the best game selections in tags on Yandex Games. Play your favorite games without downloads.',
    },
    ServiceNames.PLAYHOP: {
        'en': 'All tags on Playhop. Play the best online games free of charge.',
        'fr': 'Jouez gratuitement au meilleur Voiture jeux en ligne sur Playhop. Profitez de jouer à Voiture jeux sur mobile ou ordinateur. Aucun téléchargement ni installation requis !',
    },
    ServiceNames.ALLWEBGAMES: {'en': 'All tags on AllWebGames. Play the best online games free of charge.'},
    ServiceNames.JUEGOCASA: {'es': 'Todas las etiquetas en JuegoCasa. Juega a los mejores juegos en línea, gratis.'},
    ServiceNames.WOWSPIELE: {'de': 'Alle Tags auf WowSpiele. Spiele kostenlos die besten Online-Spiele.'},
    ServiceNames.GAMETOK: {'en': 'All tags on GameTok. Play the best online games free of charge.'},
    ServiceNames.YANGO: {'en': 'All tags on Yango Games. Play the best online games free of charge.'},
}

META_DESCRIPTION_ON_ALL_GAMES_PAGE = {
    ServiceNames.YANDEX: {
        'ru': 'Откройте лучшие подборки игр на Яндекс Игры. Играйте в любимые игры сразу и без загрузок.',
        'en': 'Discover the finest game selections on Yandex Games. Play your favorite games instantly, without any downloads required.',
    },
    ServiceNames.PLAYHOP: {'en': 'All games on Playhop. Play the best online games for free.'},
    ServiceNames.ALLWEBGAMES: {
        'en': 'All games on AllWebGames. Play the best online games for free.',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Todos los juegos en JuegoCasa. Juega a los mejores juegos en línea gratis.',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Alle Spiele WowSpiele. Spiele kostenlos die besten Online-Spiele.',
    },
    ServiceNames.GAMETOK: {'en': 'All games on GameTok. Play the best online games for free.'},
    ServiceNames.YANGO: {
        'en': 'All games on Yango Games. Play the best online games for free.',
    },
}

TAG_501_ALTERNATE_HREFS = {
    'ar': 'hsb_tsnyf_ll_b_501',
    'be': 'z_reityngam_gultsou_501',
    'de': 'mit_rangliste_501',
    'en': 'with_player_ratings_501',
    'es': 'con_clasificacion_de_jugadores_501',
    'kk': 'oiynshylardyn_reitingisimen_501',
    'ru': 's_reitingom_igrokov_501',
    'tr': 'oyuncu_dereceleri_ile_501',
    'uz': 'o_yinchilar_reytingi_bilan_501',
}

SEO_POPULAR_CATEGORY_TITLE_DESC_PAIRS = {
    ServiceNames.YANDEX: {
        'en': (
            'Popular Games Online: Play For Free On Yandex Games',
            'Play the best online Popular Games for free on Yandex Games. Enjoy playing Popular Games on mobile or desktop. No download or installation required!',
        ),
        'ru': (
            'Популярные игры Онлайн: Играйте Бесплатно На Яндекс\u00a0Игры',
            'Играйте в лучшие онлайн Популярные игры бесплатно на Яндекс Игры. Наслаждайтесь игрой в Популярные игры на мобильном устройстве или компьютере. Без скачиваний и установок!',
        ),
    },
    ServiceNames.PLAYHOP: {
        'en': (
            'Popular Games Online: Play For Free On Playhop',
            'Play the best online Popular Games for free on Playhop. Enjoy playing Popular Games on mobile or desktop. No download or installation required!',
        ),
    },
    ServiceNames.ALLWEBGAMES: {
        'en': (
            'Popular Games - Play Online for Free on AllWebGames',
            'Check out AllWebGames to play the best free Popular Games. Mobile and desktop versions available! No downloads necessary!',
        )
    },
    ServiceNames.WOWSPIELE: {
        'de': (
            'Beliebt Spiele - Kostenlos Spielen | WowSpiele',
            'Beliebt Spiele kostenlos spielen – finde deinen Favoriten und spiele direkt online auf WowSpiele, ganz ohne Anmeldung!',
        )
    },
    ServiceNames.JUEGOCASA: {
        'es': (
            'Juegos de Popular - Juega Online Gratis | JuegoCasa',
            'Juega gratis a Juegos de Popular: explora tus juegos preferidos y juega en línea en JuegoCasa, ¡sin necesidad de registro!',
        )
    },
    ServiceNames.YANGO: {
        'en': (
            'Popular Games Online: Play For Free On Yango Games',
            'Play the best online Popular Games for free on Yango Games. Enjoy playing Popular Games on mobile or desktop. No download or installation required!',
        )
    },
}

SEO_ARCADE_PAGINATION_TITLE_DESC_PAIRS = {
    ServiceNames.YANDEX: {
        'en': (
            '{page_name} — Page {num} | Yandex Games',
            'Page {num} — {page_name} on Yandex Games. No download or installation required!',
        ),
        'ru': (
            '{page_name} — Страница {num} | Яндекс\u00a0Игры',
            'Страница {num} — {page_name} на сервисе Яндекс Игры. Без скачиваний и установок!',
        ),
    },
    ServiceNames.PLAYHOP: {
        'en': (
            '{page_name} — Page {num} | Playhop',
            'Page {num} — {page_name} on Playhop. No download or installation required!',
        ),
    },
    ServiceNames.ALLWEBGAMES: {
        'en': (
            '{page_name} — Page {num} | AllWebGames',
            'Page {num} — {page_name} on AllWebGames. No download or installation required!',
        )
    },
    ServiceNames.WOWSPIELE: {
        'de': (
            '{page_name} — Seite {num} | WowSpiele',
            'Seite {num} — {page_name} auf WowSpiele. Kein Download oder Installation erforderlich!',
        )
    },
    ServiceNames.JUEGOCASA: {
        'es': (
            '{page_name} — Página {num} | JuegoCasa',
            'Página {num} — {page_name} en JuegoCasa. ¡No se requiere descarga ni instalación!',
        )
    },
    ServiceNames.YANGO: {
        'en': (
            '{page_name} — Page {num} | Yango Games',
            'Page {num} — {page_name} on Yango Games. No download or installation required!',
        )
    },
}

SEO_CATEGORIES_TRANSLATIONS = {
    'category/arcade': {
        ServiceNames.YANDEX: {
            'en': 'Arcade',
            'ru': 'Аркады',
        },
        ServiceNames.PLAYHOP: {
            'en': 'Arcade',
        },
        ServiceNames.ALLWEBGAMES: {
            'en': 'Arcade',
        },
        ServiceNames.WOWSPIELE: {
            'de': 'Arcade',
        },
        ServiceNames.JUEGOCASA: {
            'es': 'Arcade',
        },
        ServiceNames.YANGO: {
            'en': 'Arcade',
        },
    },
    'tag/tag_500': {
        ServiceNames.YANDEX: {
            'en': 'accepts Yans',
            'ru': 'принимают яны',
        },
        ServiceNames.PLAYHOP: {
            'en': 'accepts Hops',
        },
        ServiceNames.ALLWEBGAMES: {
            'en': 'accepts coins',
        },
        ServiceNames.WOWSPIELE: {
            'de': 'akzeptiert Münzen',
        },
        ServiceNames.JUEGOCASA: {
            'es': 'acepta monedas',
        },
        ServiceNames.YANGO: {
            'en': 'accepts coins',
        },
    },
}

SEO_MAIN_PAGE_TITLE = {
    ServiceNames.YANDEX: {
        'en': 'Yandex Games — Free games online to suit every taste. No downloads required',
        'ru': 'Яндекс Игры — Игры онлайн бесплатно и без установки на любой вкус',
    },
    ServiceNames.PLAYHOP: {
        'en': 'Free Online Games - Play Now On Playhop!',
    },
    ServiceNames.ALLWEBGAMES: {
        'en': 'Free Online Games - Play Now on AllWebGames.com!',
    },
    ServiceNames.WOWSPIELE: {
        'de': 'Kostenlose Spiele online spielen – entdecke über 20000 Spiele auf WowSpiele.de!',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'Juegos Gratis Online en JuegoCasa.com - ¡Juega Ahora!',
    },
    ServiceNames.YANGO: {
        'en': 'Free Online Games - Play Now on Games.Yango.com!',
    },
}

SEO_DEVELOPER_PAGE_TITLE = {
    'ru': 'Игры от ',
    'en': 'Games by ',
    'de': 'Spiele von ',
    'es': 'Juegos por ',
}

SEO_DEVELOPERS_NAME = {
    64146: {
        'ru': 'TonyUner',
        'en': 'TonyUner',
    },
    47753: {
        'ru': 'ООО &quot;ХЭППИ ГЕЙМС СТУДИО&quot;2',
        'en': 'OOO &quot;HEPPI GEJMS STUDIO&quot;2',
    },
    64440: {
        'ru': 'Ларец Кринжа',
        'en': 'Larets Krinzha',
    },
}

OG_BORDERS_YANDEX = [
    (0, 0),
    (810, 0),
    (810, 180),
    (250, 180),
    (250, 450),
    (400, 450),
    (420, 810),
    (0, 810),
]

OG_BORDERS_PLAYHOP_AWG_CATEGORY_AND_DEVELOPER = [
    (0, 0),
    (810, 0),
    (810, 180),
    (250, 180),
    (250, 475),
    (400, 475),
    (415, 810),
    (0, 810),
]

OG_BORDERS_TAG = [
    (0, 0),
    (810, 0),
    (810, 150),
    (230, 150),
    (230, 475),
    (300, 475),
    (300, 810),
    (0, 810),
]

OG_BORDERS_WOWSPIELE_JUEGOCASA_CATEGORY_AND_DEVELOPER = [
    (0, 0),
    (810, 0),
    (810, 180),
    (250, 180),
    (250, 525),
    (390, 525),
    (390, 810),
    (0, 810),
]

OG_BORDERS_JUEGOCASA_TAG = [
    (0, 0),
    (810, 0),
    (810, 180),
    (230, 180),
    (230, 475),
    (300, 475),
    (300, 810),
    (0, 810),
]

OG_IMAGE_BORDERS_DATA = {
    ServiceNames.YANDEX: {
        'main_feed': None,
        'category_feed': OG_BORDERS_YANDEX,
        'tag_feed': OG_BORDERS_YANDEX,
        'developer_page': OG_BORDERS_YANDEX,
        'game_page': None,
    },
    ServiceNames.PLAYHOP: {
        'main_feed': None,
        'category_feed': OG_BORDERS_PLAYHOP_AWG_CATEGORY_AND_DEVELOPER,
        'tag_feed': OG_BORDERS_TAG,
        'developer_page': OG_BORDERS_PLAYHOP_AWG_CATEGORY_AND_DEVELOPER,
        'game_page': None,
    },
    ServiceNames.ALLWEBGAMES: {
        'main_feed': None,
        'category_feed': OG_BORDERS_PLAYHOP_AWG_CATEGORY_AND_DEVELOPER,
        'tag_feed': OG_BORDERS_TAG,
        'developer_page': OG_BORDERS_PLAYHOP_AWG_CATEGORY_AND_DEVELOPER,
        'game_page': None,
    },
    ServiceNames.WOWSPIELE: {
        'main_feed': None,
        'category_feed': OG_BORDERS_WOWSPIELE_JUEGOCASA_CATEGORY_AND_DEVELOPER,
        'tag_feed': OG_BORDERS_TAG,
        'developer_page': OG_BORDERS_WOWSPIELE_JUEGOCASA_CATEGORY_AND_DEVELOPER,
        'game_page': None,
    },
    ServiceNames.JUEGOCASA: {
        'main_feed': None,
        'category_feed': OG_BORDERS_WOWSPIELE_JUEGOCASA_CATEGORY_AND_DEVELOPER,
        'tag_feed': OG_BORDERS_JUEGOCASA_TAG,
        'developer_page': OG_BORDERS_WOWSPIELE_JUEGOCASA_CATEGORY_AND_DEVELOPER,
        'game_page': None,
    },
    ServiceNames.YANGO: {
        'main_feed': None,
        'category_feed': None,
        'tag_feed': None,
        'developer_page': None,
        'game_page': None,
    },
}
