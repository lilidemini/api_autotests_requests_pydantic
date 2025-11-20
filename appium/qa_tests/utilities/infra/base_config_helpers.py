try:
    import yatest.common
except ModuleNotFoundError:
    import yatest_sham as yatest


def conf_env(env=None):
    if env:
        return env
    games_environment = yatest.common.get_param('games_env')
    print(games_environment)
    return games_environment


def conf_custom_url(url=None):
    if url:
        return url
    return yatest.common.get_param('custom_url')


def get_sw_oauth(sw_oauth=None, local=None):
    if local:
        sw_oauth = 'y1_local_run'
    if sw_oauth:
        sw_oauth = sw_oauth[sw_oauth.find('y1_'):]  # fmt: skip
        return sw_oauth
    else:
        sw_oauth = yatest.common.get_param('sw-oauth')
        if not sw_oauth:
            raise Exception('No SW oAuth token provided!\nFor local launch provide --games_local')
    return sw_oauth


def conf_local(local=None):
    if local:
        return local
    games_local = yatest.common.get_param('games_local')
    return True if games_local else False
