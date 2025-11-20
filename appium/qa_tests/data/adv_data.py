from enum import StrEnum

from data.locations import SWITZERLAND_FAKEGEO

# https://wiki.yandex-team.ru/pcode/eternal-banners/?from=%2Fpcode%2Fkak-zavesti-banner-v-direkte#pcode
TEXT_GRAPHIC_BANNER = 72057605666047383
ETERNAL_ADV_BANNER_PARAM = {'aim-banner-id': TEXT_GRAPHIC_BANNER}  # use only for metrika tests

PORTRAIT_STICKY_BLOCK_ID_BOTTOM = ['R-I-2163377-37', 'R-I-2163377-32', 'R-I-2163377-31', 'R-I-2163377-38']
PORTRAIT_STICKY_BLOCK_ID_TOP = ['R-I-2163377-23', 'R-I-2163377-9', 'R-I-2163377-19', 'R-I-2163377-24', 'R-I-2163377-27']
LANDSCAPE_STICKY_BLOCK_ID_BOTTOM = ['R-I-2163377-36', 'R-I-2163377-30', 'R-I-2163377-35', 'R-I-2163377-34']
LANDSCAPE_STICKY_BLOCK_ID_TOP = ['R-I-2163377-11', 'R-I-2163377-12', 'R-I-2163377-25', 'R-I-2163377-22']
LANDSCAPE_STICKY_BLOCK_ID_RIGHT = ['R-I-2163377-41']

GOOGLE_GPT_MOCK_PARAM = {'gptAdvMock': 'true', 'fakegeo': SWITZERLAND_FAKEGEO}  # работает только без прокси
ADSENSE_GPT_MOCK_PARAM = {'adsenseAdvMock': 'true', 'fakegeo': SWITZERLAND_FAKEGEO}  # работает только без прокси
# тестовые блоки от Дисейла GAMESAUTOMATION-511
GOOGLE_TEST_CATALOGUE_DESKTOP_BLOCK = '/21857590943,22960671442/Yandex.Games/Testing/Games_Desktop_970x250'
GOOGLE_TEST_INTERSTITIAL_BLOCK = '/21857590943,22960671442/Yandex.Games/Testing/Prebid_Fakefullscreen'

ADSENSE_STICKY_BLOCK_ID = {
    'portrait': {
        'gametok': '4788741256',
    },
    'landscape': {
        'gametok': '4788741256',
    },
}

# координаты десктопных google sticky блоков справа и слева
GOOGLE_STICKY_DESKTOP_RIGHT_COORD = (1058, 32)
GOOGLE_STICKY_DESKTOP_LEFT_COORD = (0, 32)

# координаты мобильных google sticky блоков снизу и сверху
GOOGLE_STICKY_PORTRAIT_BELOW_COORD = (10, 617)
GOOGLE_STICKY_LANDSCAPE_BELOW_COORD = (39, 307)
GOOGLE_STICKY_LANDSCAPE_ABOVE_COORD = (39, 0)

# координаты мобильных РСЯ sticky блоков в ландскейпе снизу, сверху и справа
STICKY_LANDSCAPE_BELOW_COORD = (0, 307)
STICKY_LANDSCAPE_ABOVE_COORD = (0, 0)
STICKY_LANDSCAPE_RIGHT_COORD = (557, 0)


PREROLL_LOG = 'Show fullscreen on start (preroll)'
PREROLL_BLOCK_ID_DESKTOP = 'R-I-2163377-7'
PREROLL_BLOCK_ID_LANDSCAPE = 'R-I-2163377-77'
PREROLL_BLOCK_ID_PORTRAIT = 'R-I-2163377-76'

RISKY_CLID = '5191223'
DISTRIBUTION_PARAMS = {'utm_source': 'distrib'}
RISKY_DISTRIBUTION_PARAMS_WITH_CLID = {'clid': RISKY_CLID, **DISTRIBUTION_PARAMS}
DISTRIBUTION_BLOCK_ID = 'distribution'
RISKY_DISTRIBUTION_BLOCK_ID = 'distribution_suspicious'
LOG_FOR_DISTRIBUTION_CATALOG = 'type=adv_show/tag=catalog'
LOG_FOR_RISKY_DISTRIBUTION_CATALOG = f'type=adv_show/clid={RISKY_CLID}/rclid={RISKY_CLID}/tag=catalog'
LOG_FOR_DISTRIBUTION_INTERSTITIAL = 'type=adv_show/tag=interstitial'
LOG_FOR_RISKY_DISTRIBUTION_INTERSTITIAL = f'type=adv_show/clid={RISKY_CLID}/rclid={RISKY_CLID}/tag=interstitial'
LOG_FOR_DISTRIBUTION_REWARDED = 'type=adv_show/tag=rewarded'
LOG_FOR_RISKY_DISTRIBUTION_REWARDED = f'type=adv_show/clid={RISKY_CLID}/rclid={RISKY_CLID}/tag=rewarded'
LOG_FOR_DISTRIBUTION_STICKY = 'type=adv_show/app_id={}/tag=sticky'
LOG_FOR_RISKY_DISTRIBUTION_STICKY = f'type=adv_show/clid={RISKY_CLID}/rclid={RISKY_CLID}/app_id={{}}/tag=sticky'

REWARDED_BLOCK_URL = '{"adv-block":{"rewarded":"R-A-123456"}}'  # invalid block for promo rewarded

# id блока Start Fullscreen
SFS_BLOCK_ID_DATA = '/distribution/mobile/interstitial_banner'

# id блока Google Catalogue
CATALOGUE_BLOCK_ID_DATA = '/desktop/catalog'

# UTM метки отключения первого interstitial
UTM_GOOGLE = {'utm_source': 'google'}
UTM_YANDEX = {'utm_source': 'yandex'}
UTM_ADV = {'utm_source': 'adv'}

# UTM метки подключения партнерской рекламы (полностью отключают нашу рекламу)
UTM_PARENT_API = {'utm_source': 'parent_window_api'}
UTM_PLAYGAMA = {'utm_medium': 'playgama'}
COC_COC_CLID = {'clid': '12546101'}

ANTI_HITCOST_EXP = '954421'

# Тестовые блоки для гугла (у которых должен быть 100% подбор - https://st.yandex-team.ru/GAMES-37372)
TEST_REWARDED_GOOGLE_BLOCK = '/22639388115/rewarded_web_example'


class InternationalAdvTypes(StrEnum):
    INTERSTITIAL = 'INTERSTITIAL'
    STICKY = 'STICKY'
    INSTREAM = 'INSTREAM'
    INSTREAM_REWARDED = 'INSTREAM_REWARDED'
    REWARDED = 'REWARDED'
    CATALOGUE_ADV = 'CATALOGUE'
    CATALOGUE_TOP = 'CATALOGUE_TOP'


class InterstitialAdvType(StrEnum):
    RSYA = 'RSYA'
    PCODE = 'PCODE'
    GOOGLE = 'GOOGLE'
    INSTREAM = 'INSTREAM'
    PROMO = 'PROMO'
    ADSENSE = 'ADSENSE'


# Блоки со 100% филрейтом
ADV_UNIVERSAL_BLOCKS = {
    InternationalAdvTypes.INTERSTITIAL: {'desktop': '/6355419/Travel/Europe', 'mobile': '/6355419/Travel/Europe'},
    InternationalAdvTypes.STICKY: {
        'desktop': '/6355419/Travel/Europe',
        'desktop_additional': '/6355419/Travel/Europe',
        'landscape': '/6355419/Travel/Europe',
        'landscape_additional': '/6355419/Travel/Europe',
        'portrait': '/6355419/Travel/Europe',
        'portrait_high': '/21775744923/example/fixed-size-banner',
    },
    InternationalAdvTypes.REWARDED: {
        'desktop': '/22639388115/rewarded_web_example',
        'mobile': '/22639388115/rewarded_web_example',
    },
    InternationalAdvTypes.INSTREAM: {
        'desktop': '/21775744923/external/single_preroll_skippable',
    },
    InternationalAdvTypes.INSTREAM_REWARDED: {
        'desktop': '/21775744923/external/single_preroll_skippable',
    },
    InternationalAdvTypes.CATALOGUE_ADV: {
        'desktop': ['/6355419/Travel/Europe'],
        'mobile': ['/6355419/Travel/Europe'],
    },
}
# Флаги для подмены блоков:
BLOCK_CHANGER_FLAGS = {
    InternationalAdvTypes.INTERSTITIAL: 'prebid_custom_block',
    InternationalAdvTypes.STICKY: 'adv_gpt_sticky_banner_ids',
    InternationalAdvTypes.REWARDED: 'prebid_rewarded_block',
    InternationalAdvTypes.INSTREAM: 'fullscreen_google_instream_ads_custom_block',
    InternationalAdvTypes.INSTREAM_REWARDED: 'fullscreen_google_instream_ads_custom_block',
    InternationalAdvTypes.CATALOGUE_ADV: 'catalog_gpt_ad_paths2',
}
