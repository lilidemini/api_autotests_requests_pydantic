from enum import Enum

from data.services_config_data import ServiceNames


class ManifestLocale(Enum):
    RU = 'ru'
    TR = 'com.tr'
    AR = 'ar'
    DE = 'de'
    ES = 'es'
    DEFAULT = 'com'


MANIFEST_DATA = {
    ServiceNames.YANDEX: {
        'ru': {
            'name': 'Яндекс Игры',
            'short_name': 'Я.Игры',
            'description': 'Бесплатные онлайн-игры на разный вкус: боевики, головоломки, гонки, игры на двоих и многое другое. Скачивать не нужно — можно играть с мобильного телефона или на компьютере.',
        },
        'en': {
            'name': 'Yandex Games',
            'short_name': 'Games',
            'description': 'Free online games for everyone: action, puzzles, racing, two-player, and more. No downloads required! Play on your mobile phone or computer.',
        },
        'tr': {
            'name': 'Yandex Games',
            'short_name': 'Games',
            'description': 'Aksiyon, bulmaca, yarış, iki kişilik oyunlar ve çok daha fazlası: Her türlü zevke uygun ücretsiz çevrimiçi oyunlar.  Oyun indirmeye gerek yok: İster telefonda ister bilgisayarda oyna.',
        },
        'ar': {
            'name': 'Yandex Games',
            'short_name': 'Games',
            'description': 'ألعاب مجانية على الإنترنت للجميع: ألعاب الحركة، الألغاز، السباقات، ألعاب لشخصين وأكثر. التنزيلات غير مطلوبة — يمكنك اللعب من هاتفك المحمول أو على جهاز الكمبيوتر الخاص بك.',
        },
    },
    ServiceNames.PLAYHOP: {
        'ru': {
            'name': 'Playhop',
            'short_name': 'Playhop',
            'description': 'Играйте онлайн бесплатно на Playhop! У нас лучшие бесплатные онлайн-игры для мобильного телефона или компьютера. Новые игры ежедневно для вашего наслаждения!',
        },
        'en': {
            'name': 'Playhop',
            'short_name': 'Playhop',
            'description': 'Play free online games on Playhop! We have the best online games for free to play on mobile or desktop. We add new games daily for you to enjoy!',
        },
        'tr': {
            'name': 'Playhop',
            'short_name': 'Playhop',
            'description': 'Playhop sitesinde ücretsiz oynayın! Cep telefonu veya bilgisayar için en iyi ücretsiz çevrimiçi oyunlar bizde. Her gününüz keyifli geçsin diye yepyeni oyunlar ekliyoruz!',
        },
        'ar': {
            'name': 'Playhop',
            'short_name': 'Playhop',
            'description': 'العب ألعاب أونلاين مجانًا على Playhop! لدينا أفضل تشكيلة ألعاب مجانية لأجهزة المحمول والحواسيب. جرّب ألعاب جديدة يوميًا واستمتع بوقتك!',
        },
    },
    ServiceNames.ALLWEBGAMES: {
        'en': {
            'name': 'AllWebGames',
            'short_name': 'AllWebGames',
            'description': 'Explore a vast collection of free online games at AllWebGames! Available on mobile and desktop, with new exciting games added daily to keep the fun going!',
        },
        'tr': {
            'name': 'AllWebGames',
            'short_name': 'AllWebGames',
            'description': 'Kendinizi AllWebGames’deki ücretsiz çevrimiçi oyunların dünyasına bırakın! Koleksiyonumuz hem mobil cihazlarda hem de bilgisayarlarda kullanılabilir. Kataloğumuza her gün yeni heyecan verici oyunlar ekliyoruz, böylece her zaman siz yeni şeyler bulacak ve oynamanın tadını çıkarmayı asla bırakmayacaksınız!',
        },
    },
    ServiceNames.WOWSPIELE: {
        'de': {
            'name': 'WowSpiele',
            'short_name': 'WowSpiele',
            'description': 'Kostenlose Spiele online – entdecke über 20000 Spiele wie Rennspiele, Mahjong, Bubble Shooter und mehr auf WowSpiele!',
        },
    },
    ServiceNames.JUEGOCASA: {
        'es': {
            'name': 'JuegoCasa',
            'short_name': 'JuegoCasa',
            'description': 'Descubre juegos gratis en JuegoCasa: sin descargas, para todas las categorías y dispositivos. ¡Juega y disfruta de nuevos juegos cada día!',
        },
    },
    ServiceNames.YANGO: {
        'en': {
            'name': 'Yango Games',
            'short_name': 'Yango Games',
            'description': 'Explore a vast collection of free online games at Yango Games! Available on mobile and desktop, with new exciting games added daily to keep the fun going!',
        },
    },
}
