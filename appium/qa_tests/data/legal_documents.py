from collections import namedtuple

from utilities.common.string_methods import get_troubleshooting_expected_url
from data.services_config_data import ServiceNames
from locators.left_menu_page_locators import LeftMenuPageLocators, PlayhopLeftMenuPageLocators

legal_documents = namedtuple('legal_documents', ['url', 'header'])
legal_documents_sidebar = namedtuple('legal_documents_sidebar', ['url', 'locator', 'header'])

FOOTER_LEGAL_DOCUMENTS = {
    'Пользовательское соглашение': legal_documents(
        '/legal/games_termsofuse/', 'Условия использования сервиса Яндекс.Игры'
    ),
    'Политика конфиденциальности': legal_documents('/legal/confidential/', 'Политика конфиденциальности'),
    'Правила рекомендаций': legal_documents(
        '/legal/recommendations/ru/#index__games', 'Правила применения рекомендательных технологий'
    ),
    'Техническая поддержка': legal_documents(get_troubleshooting_expected_url('ru'), 'Решение частых проблем'),
}


FOOTER_LEGAL_DOCUMENTS_COM = {
    'User agreement': legal_documents('/legal/games_termsofuse/', 'Terms of Use of Yandex.Games Service'),
    'Privacy policy': legal_documents('/legal/confidential/', 'Privacy Policy'),
    'Technical support': legal_documents(get_troubleshooting_expected_url('en'), 'Solutions to common problems'),
}

FOOTER_LEGAL_DOCUMENTS_PLAYHOP = {
    'User agreement': legal_documents('/termsofuse', 'Terms of Use of Playhop'),
    'Privacy policy': legal_documents('/confidential', 'Privacy Policy'),
    'Technical Support': legal_documents('/support', 'Technical Support'),
    'Digital Services Act': legal_documents('/dsa', 'Digital Services Act'),
}


FOOTER_LEGAL_DOCUMENTS_ALLWEBGAMES = {
    'User agreement': legal_documents('/termsofuse', 'Terms of Use of AllWebGames'),
    'Privacy policy': legal_documents('/confidential', 'Privacy Policy'),
    'Technical Support': legal_documents('/support', 'Technical Support'),
    'Digital Services Act': legal_documents('/dsa', 'Digital Services Act'),
}


FOOTER_LEGAL_DOCUMENTS_WOWSPIELE = {
    'Nutzungsvereinbarung': legal_documents('/termsofuse', 'Nutzungsbedingungen von Wowspiele'),
    'Datenschutz': legal_documents('/confidential', 'Datenschutzerklärung'),
    'Technischer Support': legal_documents('/support', 'Technischer Support'),
    'Gesetz über digitale Dienste': legal_documents('/dsa', 'Gesetz über digitale Dienste'),
}

FOOTER_LEGAL_DOCUMENTS_JUEGOCASA = {
    'Acuerdo de usuario': legal_documents('/termsofuse', 'Terms of Use of JuegoCasa'),
    'Política de privacidad': legal_documents('/confidential', 'Política de privacidad'),
    'Soporte Técnico': legal_documents('/support', 'Soporte Técnico'),
    'Ley de Servicios Digitales': legal_documents('/dsa', 'Ley de Servicios Digitales'),
}


FOOTER_LEGAL_DOCUMENTS_GAMETOK = {
    'User agreement': legal_documents('/termsofuse', 'Terms of Use of Gametok'),
    'Privacy policy': legal_documents('/confidential', 'Privacy Policy'),
    'Technical Support': legal_documents('/support', 'Technical Support'),
    'Digital Services Act': legal_documents('/dsa', 'Digital Services Act'),
}

FOOTER_LEGAL_DOCUMENTS_YANGO = {
    'User agreement': legal_documents('/yangogames_termsofuse', 'Terms of Use of Yango Games'),
    'Privacy policy': legal_documents('/games_confidential', 'Privacy Policy'),
    'Technical Support': legal_documents('/support', 'Technical Support'),
}


FOOTER_LEGAL_DOCUMENTS_PER_SERVICE = {
    ServiceNames.YANDEX: {'ru': FOOTER_LEGAL_DOCUMENTS, 'en': FOOTER_LEGAL_DOCUMENTS_COM},
    ServiceNames.PLAYHOP: {'en': FOOTER_LEGAL_DOCUMENTS_PLAYHOP},
    ServiceNames.ALLWEBGAMES: {'en': FOOTER_LEGAL_DOCUMENTS_ALLWEBGAMES},
    ServiceNames.WOWSPIELE: {'de': FOOTER_LEGAL_DOCUMENTS_WOWSPIELE},
    ServiceNames.JUEGOCASA: {'es': FOOTER_LEGAL_DOCUMENTS_JUEGOCASA},
    ServiceNames.GAMETOK: {'en': FOOTER_LEGAL_DOCUMENTS_GAMETOK},
    ServiceNames.YANGO: {'en': FOOTER_LEGAL_DOCUMENTS_YANGO},
}


SIDEBAR_LEGAL_DOCUMENTS = {
    'Пользовательское соглашение': legal_documents_sidebar(
        '/legal/games_termsofuse/', LeftMenuPageLocators.TERMS_OF_USE, 'Условия использования сервиса Яндекс.Игры'
    ),
    'Политика конфиденциальности': legal_documents_sidebar(
        '/legal/confidential/', LeftMenuPageLocators.CONFIDENTIAL, 'Политика конфиденциальности'
    ),
    'Правила рекомендаций': legal_documents_sidebar(
        '/legal/recommendations/ru/#index__games',
        LeftMenuPageLocators.RECOMENDATION_RULES,
        'Правила применения рекомендательных технологий',
    ),
    'Техническая поддержка': legal_documents_sidebar(
        get_troubleshooting_expected_url('ru'), LeftMenuPageLocators.HELP_LINK, 'Решение частых проблем'
    ),
    'Разработчикам': legal_documents_sidebar(
        'for-developers?utm_source=mainpage&utm_content=developers',
        LeftMenuPageLocators.DEVELOPERS,
        'Публикуйте\nигры в вебе',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_COM = {
    'User agreement': legal_documents_sidebar(
        '/legal/games_termsofuse/', LeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of Yandex.Games Service'
    ),
    'Privacy policy': legal_documents_sidebar(
        '/legal/confidential/', LeftMenuPageLocators.CONFIDENTIAL, 'Privacy Policy'
    ),
    'Publishers': legal_documents_sidebar(
        '/project/games/publishers?utm_source=mainpage&utm_content=publishers',
        LeftMenuPageLocators.PUBLISHER_LINK,
        'Join Yandex Games as an affiliate partner',
    ),
    'Help': legal_documents_sidebar(
        get_troubleshooting_expected_url('en'), LeftMenuPageLocators.HELP_LINK, 'Solutions to common problems'
    ),
    'Developers': legal_documents_sidebar(
        'for-developers?utm_source=mainpage&utm_content=developers',
        LeftMenuPageLocators.DEVELOPERS,
        'Publish games\non the web',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_PLAYHOP = {
    'User agreement': legal_documents_sidebar(
        '/termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of Playhop'
    ),
    'Privacy policy': legal_documents_sidebar('/confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Privacy Policy'),
    'Publishers': legal_documents_sidebar(
        '/publishers?utm_source=mainpage&utm_content=publishers',
        LeftMenuPageLocators.PUBLISHER_LINK,
        'Monetize your\naudience as a Playhop\naffiliate partner',
    ),
    'Help': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Technical Support'),
    'Developers': legal_documents_sidebar(
        '/developers?utm_source=mainpage&utm_content=developers',
        PlayhopLeftMenuPageLocators.DEVELOPERS,
        'Release your games on Playhop',
    ),
    'About': legal_documents_sidebar(
        '/about',
        PlayhopLeftMenuPageLocators.ABOUT_LINK,
        'Platform packed with free browser games',
    ),
    'FAQ': legal_documents_sidebar(
        '/faq',
        PlayhopLeftMenuPageLocators.FAQ_LINK,
        'Frequently asked questions',
    ),
    'Jobs': legal_documents_sidebar(
        '/jobs',
        PlayhopLeftMenuPageLocators.JOBS_LINK,
        'We’re looking for new players to join our team',
    ),
    'Digital Services Act': legal_documents_sidebar(
        '/dsa',
        PlayhopLeftMenuPageLocators.DSA_LINK,
        'Digital Services Act',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_ALLWEBGAMES = {
    'User agreement': legal_documents_sidebar(
        '/termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of AllWebGames'
    ),
    'Privacy policy': legal_documents_sidebar('/confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Privacy Policy'),
    'Help': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Technical Support'),
    'Digital Services Act': legal_documents_sidebar(
        '/dsa',
        PlayhopLeftMenuPageLocators.DSA_LINK,
        'Digital Services Act',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_WOWSPIELE = {
    'Nutzungsvereinbarung': legal_documents_sidebar(
        '/termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Nutzungsbedingungen von Wowspiele'
    ),
    'Datenschutz': legal_documents_sidebar('/confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Datenschutzerklärung'),
    'Hilfe': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Technischer Support'),
    'Gesetz über digitale Dienste': legal_documents_sidebar(
        '/dsa',
        PlayhopLeftMenuPageLocators.DSA_LINK,
        'Gesetz über digitale Dienste',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_JUEGOCASA = {
    'Acuerdo de usuario': legal_documents_sidebar(
        '/termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of JuegoCasa'
    ),
    'Política de privacidad': legal_documents_sidebar(
        '/confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Política de privacidad'
    ),
    'Ayuda': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Soporte Técnico'),
    'Ley de Servicios Digitales': legal_documents_sidebar(
        '/dsa',
        PlayhopLeftMenuPageLocators.DSA_LINK,
        'Ley de Servicios Digitales',
    ),
}


SIDEBAR_LEGAL_DOCUMENTS_GAMETOK = {
    'User agreement': legal_documents_sidebar(
        '/termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of Gametok'
    ),
    'Privacy policy': legal_documents_sidebar('/confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Privacy Policy'),
    'Help': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Technical Support'),
    'Digital Services Act': legal_documents_sidebar(
        '/dsa',
        PlayhopLeftMenuPageLocators.DSA_LINK,
        'Digital Services Act',
    ),
}

SIDEBAR_LEGAL_DOCUMENTS_YANGO = {
    'User agreement': legal_documents_sidebar(
        '/yangogames_termsofuse', PlayhopLeftMenuPageLocators.TERMS_OF_USE, 'Terms of Use of Yango Games'
    ),
    'Privacy policy': legal_documents_sidebar(
        '/games_confidential', LeftMenuPageLocators.CONFIDENTIAL, 'Privacy Policy'
    ),
    'Help': legal_documents_sidebar('/support', PlayhopLeftMenuPageLocators.HELP_LINK, 'Technical Support'),
}


SIDEBAR_LEGAL_DOCUMENTS_PER_SERVICE = {
    ServiceNames.YANDEX: {'ru': SIDEBAR_LEGAL_DOCUMENTS, 'en': SIDEBAR_LEGAL_DOCUMENTS_COM},
    ServiceNames.PLAYHOP: {'en': SIDEBAR_LEGAL_DOCUMENTS_PLAYHOP},
    ServiceNames.ALLWEBGAMES: {'en': SIDEBAR_LEGAL_DOCUMENTS_ALLWEBGAMES},
    ServiceNames.WOWSPIELE: {'de': SIDEBAR_LEGAL_DOCUMENTS_WOWSPIELE},
    ServiceNames.JUEGOCASA: {'es': SIDEBAR_LEGAL_DOCUMENTS_JUEGOCASA},
    ServiceNames.GAMETOK: {'en': SIDEBAR_LEGAL_DOCUMENTS_GAMETOK},
    ServiceNames.YANGO: {'en': SIDEBAR_LEGAL_DOCUMENTS_YANGO},
}
