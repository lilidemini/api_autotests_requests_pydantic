from data.langs_domains import LANG_RU
from data.services_config_data import services, ServiceNames
from data.categories_tags import CATEGORY_DRAFTS
from data.games import (
    EXAMPLE_GAME_ID,
    APP_ID_404_BY_RESTRICTIONS_RU,
    APP_ID_404_BY_RESTRICTIONS_COM,
    GAME_1212_APP_ID,
    GAME_HEDGIES_APP_ID,
)
from utilities.common.url_builder import ServiceURLBuilder, get_main_url_by_env
from utilities.infra.base_config_helpers import conf_custom_url, get_sw_oauth, conf_env, conf_local


class Config:
    def __init__(
        self,
        sw_oauth=None,
        env=None,
        exps=None,
        local=None,
        custom=None,
        games_service=ServiceNames.YANDEX,
        api_token=None,
        api_token_testing=None,
        admin_token=None,
        manual=False,
        testcop_oauth=None,
        testcop_skip=None,
        testcop_publish=None,
        animals_proxy_port=None,
        tvm_secret=None,
    ):
        self.DEBUG_MODE = None
        self.ANIMALS_PROXY_PORT = animals_proxy_port
        self.GAMES_SERVICE = games_service
        assert (
            self.GAMES_SERVICE in services.keys()
        ), f'Получили неподдерживаемый сервис {self.GAMES_SERVICE}, добавьте его данные в services_config_data.py'
        self.INT_SERVICE = ServiceNames.YANDEX not in self.GAMES_SERVICE  # все не-яндекс сервисы

        self.custom_url = conf_custom_url(custom)
        self.SW_OAUTH = get_sw_oauth(sw_oauth, local=local)
        self.API_TOKEN = api_token
        self.API_TOKEN_TESTING = api_token_testing
        self.ADMIN_TOKEN = admin_token
        self.MANUAL = manual
        self.testcop_oauth = testcop_oauth
        self.testcop_skip = testcop_skip
        self.testcop_publish = testcop_publish

        self.service_config = services[self.GAMES_SERVICE]
        url_base = self.service_config.url_base
        self.ENV = conf_env(env)

        if ServiceNames.YANGO in self.GAMES_SERVICE:
            if self.ENV in ['testing', 'prestable']:
                url_base = url_base.replace('games.', '')
        if self.custom_url:
            self.MAIN_URL = ServiceURLBuilder(self, url=self.custom_url).build()
        else:
            self.MAIN_URL = get_main_url_by_env(self, url_base)

        self.MAIN_URL_COM = ServiceURLBuilder(self).set_tld(self.service_config.main_international_tld).build()
        print(f'\nLaunching tests on {self.MAIN_URL_COM if animals_proxy_port else self.MAIN_URL}')

        if self.custom_url and 'admin' in self.custom_url:
            self.ADMIN_URL = ServiceURLBuilder(self, url=self.custom_url).build()
        else:
            self.ADMIN_URL = get_main_url_by_env(self, url_base='yandex.ru/console/', is_admin=True)

        default_paths = self.service_config.paths

        self.PLAY_URL = ServiceURLBuilder(self).set_game_path(EXAMPLE_GAME_ID).build()
        self.PLAY_URL_CASINO = ServiceURLBuilder(self).set_game_path('219275').build()
        self.PLAY_18_PLUS_GAME = ServiceURLBuilder(self).set_game_path('265803').build()
        self.PLAY_URL_TESTS = ServiceURLBuilder(self).set_game_path('274288').build()
        self.PLAY_URL_IMITATIONS = ServiceURLBuilder(self).set_game_path('100105').build()
        self.GAME_WITH_LB_URL = ServiceURLBuilder(self).set_game_path('96675').build()
        self.GAME_WITH_HIGH_INTERNATIONAL_RATING_URL = ServiceURLBuilder(self).set_game_path('253647').build()
        self.GAME_INFO_WITH_CASINO = (
            ServiceURLBuilder(self).set_category_path('casino').set_fragment('app=219275').build()
        )
        self.EDITORS_CHOICE_URL = ServiceURLBuilder(self).set_category_path('editors_choice').build()
        self.ARCADE_URL = ServiceURLBuilder(self).set_category_path('arcade').build()
        self.NOVELS_URL = ServiceURLBuilder(self).set_category_path('novels').build()
        self.PUZZLES_URL = ServiceURLBuilder(self).set_category_path('puzzles').build()
        self.PUZZLES_URL_COM = ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_category_path('puzzles').build()
        self.HUB_TAG_PAGE_URL = ServiceURLBuilder(self).add_path_segment(f'{default_paths.tags}').build()
        self.HUB_CATEGORY_PAGE_URL = ServiceURLBuilder(self).add_path_segment(f'{default_paths.categories}').build()
        self.CASINO_URL = ServiceURLBuilder(self).set_category_path('casino').build()
        self.AD_CHECK_GAME_URL_OM_NOM_RUN = ServiceURLBuilder(self).set_game_path('153785').build()
        self.BUBBLE_CLASSIC = ServiceURLBuilder(self).set_game_path('200573').build()
        self.GAME_BUBBLE_HIT = ServiceURLBuilder(self).set_game_path('96751').build()
        self.GAME_WITHOUT_FS = ServiceURLBuilder(self).set_game_path('183729').build()
        self.GAME_BATTLE_ROYALE = ServiceURLBuilder(self).set_game_path('180027').build()
        self.GAME_WITH_RW_WITHOUT_FS = ServiceURLBuilder(self).set_game_path('171361').build()
        self.GAME_URL_MINING_EMPIRE_COM = ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_game_path('166420').build()
        self.GAME_URL_SKY_RACE = ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_game_path('255242').build()
        self.GAME_URL_1212 = ServiceURLBuilder(self).set_game_path(GAME_1212_APP_ID).build()
        self.GAME_URL_1212_INGAME_CHECKS = (
            ServiceURLBuilder(self).set_game_path('466242').build()
        )  # стабильная версия для автотестов, недоступна в межнаре
        self.GAME_URL_BUBBLE_AROUND = ServiceURLBuilder(self).set_game_path('363315').build()
        self.GAME_URL_BLOCK_PUZZLE = ServiceURLBuilder(self).set_game_path('329097').build()
        self.TAG_URL = ServiceURLBuilder(self).set_tag_path('3d_44').build()
        self.TAG_SMALL_FEED_URL = ServiceURLBuilder(self).set_tag_path('orion_197').build()
        self.HELLO_KITTY_TAG_URL = ServiceURLBuilder(self).set_tag_path('hello_kitty_328').build()
        self.STAR_WARS_TAG_URL = ServiceURLBuilder(self).set_tag_path('zvezdnye_voiny_112').build()
        self.LOGICAL_TAG_URL = ServiceURLBuilder(self).set_tag_path('logicheskie_148').build()
        self.CAR_TAG_URL = ServiceURLBuilder(self).set_tag_path('car_47').build()
        self.GAME_INFO_1212 = ServiceURLBuilder(self).set_fragment(f'app={GAME_1212_APP_ID}').build()
        self.APPLICATION_INFO = ServiceURLBuilder(self).set_fragment('app=183834').build()
        self.PROMOS_URL = ServiceURLBuilder(self).add_path_segment('promos').build()

        self.CATEGORY_LINKS = {
            'ru': [ServiceURLBuilder(self).set_category_path(x).build() for x in CATEGORY_DRAFTS],
            'en': [
                ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_category_path(x).build() for x in CATEGORY_DRAFTS
            ],
            'de': [
                ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_category_path(x).build() for x in CATEGORY_DRAFTS
            ],
            'es': [
                ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_category_path(x).build() for x in CATEGORY_DRAFTS
            ],
        }
        self.EXTERNAL_HOSTING_GAME = ServiceURLBuilder(self).set_game_path('99290').build()
        self.DIST_APP_AD_CHECK_GAME = ServiceURLBuilder(self).set_game_path('166420', is_dist_app=True).build()
        self.DIST_APP_WITHOUT_AD_CHECK_GAME = (
            ServiceURLBuilder(self).set_game_path(GAME_HEDGIES_APP_ID, is_dist_app=True).build()
        )
        self.DIST_APP_DISTRIBUTION_GAME = ServiceURLBuilder(self).set_game_path('182464', is_dist_app=True).build()
        self.DEVELOPER_URL = (
            ServiceURLBuilder(self).add_path_segment('developer').add_query_params(name='Overmobile').build()
        )
        self.DEVELOPER_URL_WITHOUT_LOGO = (
            ServiceURLBuilder(self).add_path_segment('developer').add_query_params(name='Positron Dynamics').build()
        )
        self.PROFILE_URL = ServiceURLBuilder(self).add_path_segment('user').build()
        self.URL_404 = ServiceURLBuilder(self).add_path_segment('test').build()
        self.URL_404_BY_RESTRICTIONS_RU = ServiceURLBuilder(self).set_game_path(APP_ID_404_BY_RESTRICTIONS_RU).build()
        self.URL_404_BY_RESTRICTIONS_COM = (
            ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_game_path(APP_ID_404_BY_RESTRICTIONS_COM).build()
        )
        self.SDK_URL = 'https://games-prestable.yandex.ru/games/sdk-test/'
        self.LOCAL = conf_local(local)
        self.SEARCH_URL = ServiceURLBuilder(self).add_path_segment('search').build()
        self.SEARCH_URL_MANY_GAMES = (
            ServiceURLBuilder(self).add_path_segment('search').add_query_params(query='game').build()
        )
        self.DEVELOPER_URL_MANY_GAMES = ServiceURLBuilder(self).add_path_segment('developer/48591').build()
        self.DEVELOPER_URL_MANY_GAMES_2 = ServiceURLBuilder(self).add_path_segment('developer/104').build()
        self.DEVELOPER_URL_ONE_GAME = ServiceURLBuilder(self).add_path_segment('developer/25182').build()
        self.DEVELOPER_URL_FEW_GAMES = ServiceURLBuilder(self).add_path_segment('developer/64834').build()
        self.INSTALL_URL = ServiceURLBuilder(self).add_path_segment('install').build()
        self.BEST_GAMES_URL = ServiceURLBuilder(self).add_path_segment('best-online-browser-games').build()
        self.ADMIN_URL_APPLICATION_PANEL = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/99920')
            .set_fragment('application-panel')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_PUBLICATION = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/96909')
            .set_fragment('application-info-draft')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_AB_EXP_DEV = (
            ServiceURLBuilder(self, url=self.ADMIN_URL).add_path_segment('application/100174').build()
        )
        self.ADMIN_URL_DRAFT_FOR_AB_EXP_ADMIN = (
            ServiceURLBuilder(self, url=self.ADMIN_URL).add_path_segment('application/353971').build()
        )
        self.ADMIN_URL_DRAFT_FOR_PROMO_ADS = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('direct')
            .build()
        )
        self.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('ads')
            .build()
        )
        self.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('application-purchases')
            .build()
        )
        self.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES_2 = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/101931')
            .set_fragment('application-purchases')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_AB_TEST_ICONS = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('application-abt')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_CHECK_REDIRECT_TO_DRAFT = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/101931')
            .set_fragment('application-info-draft')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS = (
            ServiceURLBuilder(self, url=self.ADMIN_URL).add_path_segment('application/1000000592').build()
        )
        self.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE = (
            ServiceURLBuilder(self, url=self.ADMIN_URL).add_path_segment('application/1000000610').build()
        )
        self.ADMIN_URL_WITH_NEW_PROFILE_FLAG = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('developer/10')
            .add_query_params(itsflags='{"isNewDeveloperPageEnable":true}')
            .build()
        )
        self.ADMIN_URL_DRAFT_FOR_TRANSLATION = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('application-info-game-translation')
            .build()
        )
        self.ADMIN_APPLICATION_DRAFT_PAGE = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/1000000000')
            .set_fragment('application-info-draft')
            .build()
        )
        self.ADMIN_APPLICATION_DRAFT_PAGE_METRICS_TAB = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('metrics')
            .build()
        )
        self.ADMIN_APPLICATION_DRAFT_PAGE_METRICS_INAP_TAB = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment(f'application/{GAME_1212_APP_ID}')
            .set_fragment('inapp')
            .build()
        )

        self.UNAVAILABLE_GAME_MOBILE = ServiceURLBuilder(self).set_game_path('97317').build()
        self.UNAVAILABLE_GAME_DESKTOP = ServiceURLBuilder(self).set_game_path('165635').build()
        self.GAME_URL_HEDGIES = ServiceURLBuilder(self).set_game_path('96967').build()
        self.GAME_URL_BATTLE_ARENA_RPG = ServiceURLBuilder(self).set_game_path('184531').build()
        self.GAME_URL_AD_ON_START = ServiceURLBuilder(self).set_game_path('202075').build()
        self.GAME_SKATE_HOOLIGANS = ServiceURLBuilder(self).set_game_path('138760').build()
        self.DISTRIB_PARTNER_URL = 'https://www.sport-express.ru/games/yandex/'
        self.TV_SUP_URL = (
            ServiceURLBuilder(self, url=self.MAIN_URL)
            .add_path_segment('tv-support')
            .add_query_params({'utm_source': 'tv'})
            .build()
        )
        self.GAME_URL_EMPTY_LEADERBOARD = ServiceURLBuilder(self).set_game_path('289666').build()
        self.GAME_IO = ServiceURLBuilder(self).set_game_path('186214').build()
        self.GAME_URL_WORDS_FROM_WORDS = ServiceURLBuilder(self).set_game_path('99195').build()
        self.NEW_CATEGORY = ServiceURLBuilder(self).set_category_path('new').build()
        self.IGROTOK_URL = 'https://igrotok.yandex.ru/games/?utm_source=igrotok'
        self.ADMIN_APPLICATION_DRAFT_PAGE_PROMOTIONS_TAB = (
            ServiceURLBuilder(self, url=self.ADMIN_URL)
            .add_path_segment('application/96458')
            .set_fragment('application-promotions')
            .build()
        )
        self.TOP_GAMES_TAG = ServiceURLBuilder(self).set_tag_path('top_igry_856').build()
        self.TOP_GAMES_TAG_COM = ServiceURLBuilder(self, url=self.MAIN_URL_COM).set_tag_path('top_856').build()

    def make_url(
        self,
        base_url,
        params=None,
        custom_tld=None,
        lang=None,
        draft=False,
        app_param=None,
        fragment=None,
        straight=False,
        skip_debug_flag=False,
        metrika_debug=False,
        game_id=None,
    ):
        params = dict() if not params else params.copy()
        url_builder = ServiceURLBuilder(self, url=base_url)
        if self.DEBUG_MODE and not skip_debug_flag:
            url_builder.add_query_params(params={'debug-mode': 1})
        if draft:
            url_builder.add_query_params(draft=True)
        if metrika_debug:
            url_builder.add_query_params(_ym_debug=1)
        if custom_tld:
            url_builder.set_tld(custom_tld)
        if fragment:
            params['app'] = app_param
        if app_param:
            if fragment:
                fragment += f'app={app_param}'
            else:
                fragment = f'app={app_param}'
        if fragment:
            url_builder.set_fragment(fragment)
        if game_id:
            url_builder.set_game_path(game_id)
        if lang:
            if straight:
                url_builder.set_lang_directory(lang)
            else:
                url_builder.add_query_params(lang=lang)
        if params:
            url_builder.add_query_params(params=params)
        return url_builder.build()

    def start_url(self, lang=LANG_RU, url=None, **kwargs):
        if lang != LANG_RU:
            default_int_tld = self.service_config.main_international_tld
            url = self.make_url(url, custom_tld=default_int_tld, lang=lang, **kwargs)
        else:
            url = self.make_url(url, **kwargs)
        return url
