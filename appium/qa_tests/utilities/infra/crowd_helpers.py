import urllib.parse
from data.services_config_data import ServiceNames, services


def get_crowd_prefix(config):
    """
    Метод для получения префикса крауд-стенда (например, pull-123 или пустой префикс)
    """
    custom_url = config.getoption('custom_url', None)
    pull_prefix = ''

    if custom_url:
        url_parts = list(urllib.parse.urlparse(custom_url))
        endpoint_parts = url_parts[1].split('.')

        if endpoint_parts[0] != 'crowdtest':
            pull_prefix = f'{endpoint_parts[0]}.'

    return pull_prefix


def get_crowd_stand_urls(config):
    """
    Метод для генерации пары (домен, краудтестинг-ссылка), нужных для авторизации на краудтестинг-портал
    """
    results = []
    pull_prefix = get_crowd_prefix(config)

    games_service = config.getoption('games_service', ServiceNames.YANDEX)
    main_service_domains = services[games_service].main_domains
    postfix = services[games_service].domain_postfix

    if games_service in [ServiceNames.YANDEX, ServiceNames.YANGO]:
        main_service_domains = [f'games.{service_domain}' for service_domain in main_service_domains]

    for service_domain in main_service_domains:
        results.append(f'https://{pull_prefix}crowdtest.{service_domain}/{postfix}')
    return results


def replace_url_with_games_service(custom_url: str, url_base: str) -> str:
    """
    Метод нужен для замены custom_url под выбранный в запуске games_service и получения валидной ссылки.
    Метод парсит custom_url, вырезает оттуда лишний / и path /games/ при наличии,
    и заменяет окончание ссылки на указанный url_base.
    Для крауда также дополнительно модифицируется часть ссылки .games. при необходимости.
    """

    if ServiceNames.YANGO in url_base:
        # для Янго различается формирование ссылок на пре-проде и крауд/прод окружениях
        if 'games-test' in custom_url or 'prestable' in custom_url:
            url_base = url_base.replace('games.', '')

    if 'crowdtest' in custom_url:
        # only yandex crowdtest pull stands have games. prefix
        if 'yandex' in url_base:
            url_base = f'games.{url_base}'
        else:
            custom_url = custom_url.replace('.games', '')

    url_parts = list(urllib.parse.urlparse(custom_url))
    domain = url_parts[1].split('.')
    domain[-1] = url_base  # replace last url part with service url_base
    domain.pop(-2)  # remove redundant service name (its in url_base already)
    url_parts[1] = '.'.join(domain)
    url_parts[3] = ''  # remove extra /games/ (its in url_base already)
    url_parts[2] = ''  # remove extra slash
    return urllib.parse.urlunparse(url_parts)
