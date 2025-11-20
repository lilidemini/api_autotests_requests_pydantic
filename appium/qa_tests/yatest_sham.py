import sys


def get_custom_url():
    custom_url = [x for x in sys.argv if '--custom_url=' in x]
    if custom_url:
        return custom_url[0].split('--custom_url=')[1]
    else:
        return None


def get_env():
    return 'prestable' if '--games_env=prestable' in sys.argv else 'production'


def get_exps():
    exps = [x for x in sys.argv if '--games_exp' in x]
    if exps:
        exp_str = exps[0]
        return exp_str.split('--games_exp=')[1]
    else:
        return ''


def get_sw_oauth():
    sw_oauth = [x for x in sys.argv if '--sw-oauth' in x]
    if sw_oauth:
        sw_oauth = sw_oauth[0]
        return sw_oauth
    else:
        return ''


def get_local():
    local = [x for x in sys.argv if '--games_local=' in x]
    if not local:
        return False
    if local:
        local_str = local[0]
        return True if local_str.split('--games_local=')[1] == 'yes' else False


class common:
    def __init__(self):
        print("USING yatest_sham.py TO OVERRIDE MISSING yatest - FOR DEBUGGING PURPOSES ONLY")

    @staticmethod
    def get_param(param):
        params = {
            'sw_oauth': get_sw_oauth(),
            'custom_url': get_custom_url(),
            'games_env': get_env(),
            'games_exp': get_exps(),
            'games_local': get_local(),
        }
        return params.get(param)
