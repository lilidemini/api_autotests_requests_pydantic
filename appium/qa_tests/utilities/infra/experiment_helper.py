import urllib

from utilities.api_helpers.base_client import APIHelper
from data.infra_const import DEFAULT_EXP


def add_experiment_to_games_exp_list(current_exp: str, exp_to_add: str) -> str:
    # если экспы в названии теста не совпадают с экспами прогона - применяем их вместе
    if current_exp != DEFAULT_EXP and current_exp != exp_to_add:
        current_exp += f'_{exp_to_add}'
    else:
        current_exp = exp_to_add
    return current_exp


def apply_experiments(driver, config, experiments):
    main_host_parts = list(urllib.parse.urlparse(config.MAIN_URL))[1].split('.')  # main url part after https://
    main_tlds = driver.service_config.main_tld_list
    current_domains = []  # список доменов на окружении, e.g. ['crowdtest.playhop.com']
    for tld in main_tlds:
        main_host_parts[-1] = tld
        current_domains.append('.'.join(main_host_parts))

    prod_domains = driver.service_config.main_domains

    for domain in current_domains:
        for prod_domain in prod_domains:
            if prod_domain in domain:
                yexp_cookie = APIHelper(config).get_experiment_cookie_value(experiments, domain=prod_domain)
                driver._push_cookie(domain=f'.{prod_domain}', name='yexp', value=yexp_cookie)
                break
