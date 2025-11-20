import pytest

from conftest import Config
from data.langs_domains import DEFAULT_LANGS, DEFAULT_LANGS_WITH_RTL
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from data.clid_gclid import CLID as TEST_CLID
from data.games import TEST_GAME_ID, EXAMPLE_GAME_ID, GAME_1212_APP_ID
from utilities.common.url_builder import URLBuilder, ServiceURLBuilder


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_basic():
    config = Config(sw_oauth='yt_test')
    assert config.start_url() == f"{config.MAIN_URL}"


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_basic_with_params():
    config = Config(sw_oauth='yt_test')
    assert config.start_url(app_param=1111) == f"{config.MAIN_URL}#app=1111"


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_basic_nonstandard_url():
    config = Config(sw_oauth='yt_test')
    assert config.start_url(url=config.MAIN_URL + 'user') == f"{config.MAIN_URL}user"


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_basic_com():
    config = Config(sw_oauth='yt_test')
    assert config.start_url(lang='en') == f"{config.MAIN_URL_COM}?lang=en"


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('tgi', [18266, TEST_GAME_ID])
def test_app_param(lang, tgi):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, app_param=tgi) == f'https://yandex.com/games/?lang=en#app={tgi}'
        if lang == 'en'
        else f"{config.MAIN_URL}?app={tgi}"
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_app_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=f"{config.MAIN_URL}app/96458")
        == f"{config.MAIN_URL if lang == 'ru' else config.MAIN_URL_COM}app/96458{'?lang=en' if lang == 'en' else ''}"
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_developer_preset_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.DEVELOPER_URL) == f'{config.MAIN_URL_COM}developer?name=Overmobile&lang=en'
        if lang == 'en'
        else config.DEVELOPER_URL
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_developer_custom_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.MAIN_URL + 'developer', params={'name': 'Rem777'})
        == f'{config.MAIN_URL_COM if lang != "ru" else config.MAIN_URL}developer?{f"lang={lang}&" if lang != "ru" else ""}name=Rem777'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_profile_preset_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.PROFILE_URL) == f'{config.MAIN_URL_COM}user?lang=en'
        if lang == 'en'
        else config.PROFILE_URL
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_404_preset_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.URL_404) == f'{config.MAIN_URL_COM}test?lang=en'
        if lang == 'en'
        else config.URL_404
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_clid_url():
    config = Config(sw_oauth='yt_test')
    assert config.make_url(config.start_url(), params={'clid': TEST_CLID}) == f"{config.MAIN_URL}?clid={TEST_CLID}"
    assert (
        config.make_url(config.GAME_URL_1212, params={'clid': TEST_CLID}) == f"{config.GAME_URL_1212}?clid={TEST_CLID}"
    )
    assert config.make_url(f"{config.MAIN_URL}app/96751", params={'clid': 2}) == f"{config.MAIN_URL}app/96751?clid=2"
    assert config.make_url(f"{config.MAIN_URL}", params={'clid': ''}) == f"{config.MAIN_URL}?clid="


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_play_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.PLAY_URL) == f'{config.MAIN_URL_COM}app/{EXAMPLE_GAME_ID}?lang=en'
        if lang == 'en'
        else config.PLAY_URL
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_1212_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.GAME_URL_1212) == f'{config.MAIN_URL_COM}app/{GAME_1212_APP_ID}?lang=en'
        if lang == 'en'
        else config.GAME_URL_1212
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_user_url(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, url=config.MAIN_URL + 'user') == config.MAIN_URL + 'user'
        if lang == 'ru'
        else config.MAIN_URL_COM + 'user' + f'?lang={lang}'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_url_custom_params(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(
            lang, url=config.MAIN_URL, params={'unsubscribe_push_type': 'whats_new', 'unsubscribe_error': 'unknown'}
        )
        == f'{config.MAIN_URL_COM if lang != "ru" else config.MAIN_URL}?{f"lang={lang}&" if lang != "ru" else ""}unsubscribe_push_type=whats_new&unsubscribe_error=unknown'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_url_fragment(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, app_param=96458)
        == f'{config.MAIN_URL if lang == "ru" else config.MAIN_URL_COM}{"?lang=en" if lang == "en" else ""}#app={96458}'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', ['ar', 'ru'])
def test_url_straight_lang(lang):
    config = Config(sw_oauth='yt_test')
    assert (
        config.start_url(lang, straight=True)
        == f'{config.MAIN_URL if lang == "ru" else config.MAIN_URL_COM}{"ar" if lang == "ar" else ""}'
    )
    assert (
        config.start_url(lang, straight=True, app_param=96458)
        == f'{config.MAIN_URL if lang == "ru" else config.MAIN_URL_COM}{"ar#app=96458" if lang == "ar" else "#app=96458"}'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('query', ['?query=query', '?query1=1&query2=2'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_url_new_params(lang, query):
    config = Config(sw_oauth='yt_test')

    assert (
        config.start_url(lang, url=f'https://yandex.ru/games/{query}')
        == f'{config.MAIN_URL+query if lang == "ru" else config.MAIN_URL_COM+query}{f"&lang={lang}" if lang != "ru" else ""}'
    )
    assert (
        config.start_url(lang, url=f'https://yandex.ru/games/{query}', straight=True, app_param=96458)
        == f'{config.MAIN_URL if lang == "ru" else config.MAIN_URL_COM}{f"{lang}{query}#app=96458" if lang != "ru" else f"{query}#app=96458"}'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('env', ['prestable', 'production', 'crowdtest'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_url_env_games(lang, env):
    config = Config(sw_oauth='yt_test', env=env)
    if env == 'prestable':
        environment_for_url = 'games-prestable.'
    elif env == 'production':
        environment_for_url = ''
    elif env == 'crowdtest':
        environment_for_url = 'crowdtest.games.'

    if lang == 'ar':
        lang_part = '?lang=ar'
    elif lang == 'en':
        lang_part = '?lang=en'
    else:
        lang_part = ''

    url_to_assert = f'https://{environment_for_url}yandex.{"ru" if lang == "ru" else "com"}/games/{lang_part}'

    assert config.start_url(lang) == url_to_assert


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('env', ['prestable', 'production', 'crowdtest'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_url_env_games_playhop(lang, env):
    config = Config(sw_oauth='yt_test', env=env, games_service='playhop')
    if env == 'prestable':
        environment_for_url = 'games-prestable.'
    elif env == 'production':
        environment_for_url = ''
    elif env == 'crowdtest':
        environment_for_url = 'crowdtest.'

    if lang == 'ar':
        lang_part = '?lang=ar'
    elif lang == 'en':
        lang_part = '?lang=en'
    else:
        lang_part = ''

    url_to_assert = f'https://{environment_for_url}playhop.com/{lang_part}'

    assert config.start_url(lang) == url_to_assert


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_complex_url_w_path(config):
    """Строим сложный URL с path segments и query params"""
    builder = (
        URLBuilder(config, 'https://yandex.ru/games')
        .add_path_segment('app')
        .add_path_segment('96751')
        .add_query_params(fakegeo={'region_id': 87, 'parents': [84]}, test=True)
    )
    assert (
        builder.build()
        == 'https://yandex.ru/games/app/96751?fakegeo=%7B%22region_id%22%3A87%2C%22parents%22%3A%5B84%5D%7D&test=true'
    )

    result_custom_build = (
        ServiceURLBuilder(config, tld='com')
        .set_game_path(96751)
        .set_lang_directory('ar')
        .add_query_params(params={'debug-mode': 1})
        .build()
    )
    assert result_custom_build == 'https://yandex.com/games/ar/app/96751?debug-mode=1'

    wowspiele_config = Config(sw_oauth='yt_test', games_service='wowspiele')
    result_custom_build_wowspiele = (
        ServiceURLBuilder(wowspiele_config).set_game_path(96751).add_query_params(params={'debug-mode': 1}).build()
    )
    assert result_custom_build_wowspiele == 'https://wowspiele.de/spiel/96751?debug-mode=1'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_modify_existing_url(config):
    """Модификация существующего URL с добавлением query params"""
    modified = URLBuilder.url(config, 'https://playhop.com/path?old=param').add_query_params(new='value').build()
    assert modified == 'https://playhop.com/path?old=param&new=value'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_build_from_config_only(config):
    """URL без указания ссылки, только на основе конфига"""
    url_from_empty = URLBuilder(config).add_query_params(_ym_debug=1).build()
    assert url_from_empty == 'https://yandex.ru/games/?_ym_debug=1'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_change_tld(config):
    """URL с заменой TLD"""
    url_change_tld = URLBuilder(config).set_tld('com').build()
    assert url_change_tld == 'https://yandex.com/games/'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_specific_tld_and_fragment(config):
    """URL с заменой TLD при создании класса и с фрагментом с инфо об игре"""
    url_specific_tld_and_fragment = URLBuilder(config, tld='kz').set_fragment('app=187515').build()
    assert url_specific_tld_and_fragment == 'https://yandex.kz/games/#app=187515'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_tld_fragment_and_query_params(config):
    """URL с фрагментом, заменой TLD и query параметрами (включая параметр с тире)"""
    result = (
        URLBuilder(config, base_url='https://playhop.com/#app=187515', tld='de')
        .add_query_params(params={'debug-mode': 1}, test=True)
        .build()
    )
    assert result == 'https://playhop.de/?debug-mode=1&test=true#app=187515'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize(
    'env, env_prefix',
    [
        ('prestable', 'games-prestable.'),
        ('testing', 'games-test.'),
        ('production', ''),
        ('crowdtest', 'crowdtest.games.'),
    ],
)
def test_new_language_directory(env, env_prefix):
    """URL с языковой директорией"""
    config = Config(
        sw_oauth='123',
        env=env,
        local=False,
        custom=None,
        games_service=ServiceNames.YANDEX,
    )
    result = (
        URLBuilder(config, tld='com')
        .add_path_segment('ar')
        .add_path_segment('category/casino')
        .add_query_params(params={'debug-mode': 1})
        .build()
    )
    assert result == f'https://{env_prefix}yandex.com/games/ar/category/casino?debug-mode=1'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_change_language_directory(config):
    config.env = 'crowdtest'
    """Модификация полного URL под языковую директорию"""
    result = (
        ServiceURLBuilder(config, url='https://crowdtest.games.yandex.com/games/category/casino?debug-mode=1')
        .set_lang_directory('ar')
        .build()
    )
    assert result == 'https://crowdtest.games.yandex.com/games/ar/category/casino?debug-mode=1'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_replace_language_directory(config):
    """Модификация URL с заменой существующей языковой директории"""
    config.env = 'crowdtest'
    result = (
        ServiceURLBuilder(config, url='https://crowdtest.games.yandex.com/games/ar/category/casino?debug-mode=1')
        .set_lang_directory('kz')
        .build()
    )
    assert result == 'https://crowdtest.games.yandex.com/games/kz/category/casino?debug-mode=1'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_backend_build_modification(config):
    """Модификация параметров при использовании билдов бекенда"""
    config.env = 'crowdtest'
    backend_url = (
        'https://pull-5457517.games-test.yandex.ru/games/?srcrwr=URL:games-backend-testing-pr-5309609-41.'
        'sas.yp-c.yandex.net:443:5000&srcrwr=SDK:games-backend-external-testing-pr-72.sas.yp-c.yandex.net:'
        '443:5000&srcrwr=EXTERNALURL:games-backend-testing-pr-5309609-41.sas.yp-c.yandex.net:443:5000'
    )
    result = URLBuilder(config, base_url=backend_url).add_query_params(params={'debug-mode': 1}).set_tld('com').build()
    assert result == (
        'https://pull-5457517.games-test.yandex.com/games/?srcrwr=URL%3Agames-backend-testing-pr-5309609-41.'
        'sas.yp-c.yandex.net%3A443%3A5000&srcrwr=SDK%3Agames-backend-external-testing-pr-72.sas.yp-c.yandex.net%3A443%3A5000'
        '&srcrwr=EXTERNALURL%3Agames-backend-testing-pr-5309609-41.sas.yp-c.yandex.net%3A443%3A5000&debug-mode=1'
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_experiment_flags_modification(config):
    """Модификация Base URL с флагами экспериментов"""
    config.env = 'crowdtest'
    experiment_url = (
        'https://crowdtest.games.yandex.ru/games/app/96751?flags='
        '{"events_on_game_page.after_first_sticky_refresh":true,'
        '"adv_sticky_banner_refresh_interval":15000}'
    )
    result = (
        URLBuilder(config, base_url=experiment_url)
        .add_query_params(_ym_debug=1, flags={'splash_screen_time_limit': 1})
        .set_tld('com')
        .build()
    )

    result_w_params = (
        URLBuilder(config, base_url=experiment_url)
        .add_query_params(params={'_ym_debug': '1', 'flags': '{"splash_screen_time_limit":1}'})
        .set_tld('com')
        .build()
    )

    expected_url = (
        'https://crowdtest.games.yandex.com/games/app/96751?flags=%7B%22events_on_game_page.after_first_sticky_refresh'
        '%22%3Atrue%2C%22adv_sticky_banner_refresh_interval%22%3A15000%2C%22splash_screen_time_limit%22%3A1%7D'
        '&_ym_debug=1'
    )
    assert result == result_w_params == expected_url


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_change_dict_params_replace_bool(config):
    """URL с флагами, где ожидаем дополнение флагов, но замену bool значения"""
    result = (
        URLBuilder(
            config,
            base_url='https://yandex.com/games/?flags='
            '{"events_on_game_page.after_first_sticky_refresh":true}&test_param=true',
        )
        .add_query_params(flags={'splash_screen_time_limit': 1}, test_param=False)
        .build()
    )
    assert (
        result == 'https://yandex.com/games/?flags=%7B%22events_on_game_page.after_first_sticky_refresh%22%3Atrue%2C%'
        '22splash_screen_time_limit%22%3A1%7D&test_param=false'
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_replace_params(config):
    """URL с флагами, где ожидаем замену bool значения и содержимого флагов"""
    result = (
        URLBuilder(
            config,
            base_url='https://yandex.com/games/?flags='
            '{"events_on_game_page.after_first_sticky_refresh":true}&test_param=true',
        )
        .add_query_params(
            params={'flags': '{"events_on_game_page.after_first_sticky_refresh":false}'}, test_param='false'
        )
        .build()
    )
    assert (
        result == 'https://yandex.com/games/?flags=%7B%22events_on_game_page.after_first_sticky_refresh%22%3Afalse%7D'
        '&test_param=false'
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_change_language_directory_playhop(config):
    """Модификация полного URL под языковую директорию"""

    config = Config(sw_oauth='yt_test', games_service='playhop')

    result = ServiceURLBuilder(config).set_lang_directory('ar').build()
    assert result == 'https://playhop.com/ar'

    result_dif_lang_dir = ServiceURLBuilder(config, url=result).set_lang_directory('kz').build()
    assert result_dif_lang_dir == 'https://playhop.com/kz'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_base_url_replacement_per_service(config):
    result_yandex = (
        ServiceURLBuilder(config, url='https://playhop.com/#app=187515')
        .add_query_params(params={'debug-mode': 1})
        .build()
    )
    assert result_yandex == 'https://yandex.ru/games/?debug-mode=1#app=187515'

    config_playhop = Config(sw_oauth='yt_test', games_service='playhop')
    result_playhop = (
        ServiceURLBuilder(config_playhop, url=result_yandex).add_query_params(params={'debug-mode': 3}).build()
    )
    assert result_playhop == 'https://playhop.com/?debug-mode=3#app=187515'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
def test_new_base_url_crowd_replacement_per_service(config):
    config.env = 'crowdtest'
    result_yandex = (
        ServiceURLBuilder(
            config,
            url='https://crowdtest.wowspiele.de/?lang=de&flags=%7B%22splash_screen_time_limit%22%3A1%7D&skip-guard=1',
        )
        .add_query_params(params={'debug-mode': 1})
        .build()
    )
    assert (
        result_yandex
        == 'https://crowdtest.games.yandex.ru/games/?lang=de&flags=%7B%22splash_screen_time_limit%22%3A1%7D'
        '&skip-guard=1&debug-mode=1'
    )

    config_juegocasa = Config(sw_oauth='yt_test', games_service='juegocasa', env='crowdtest')
    result_juegocasa = (
        ServiceURLBuilder(config_juegocasa, url=result_yandex).add_query_params(params={'debug-mode': 3}).build()
    )
    assert (
        result_juegocasa == 'https://crowdtest.juegocasa.com/?lang=de&flags=%7B%22splash_screen_time_limit%22%3A1%7D'
        '&skip-guard=1&debug-mode=3'
    )
