from copy import deepcopy

from data.service_paths import PathKeys
from data.services_config_data import ServiceConfig


def change_tld_paths_configuration(
    service_config: ServiceConfig, expected_tld: str = PathKeys.DEFAULT
) -> ServiceConfig:
    """
    Безопасное изменение языка в копии сервисного конфига (для многопоточки и с учетом сессионной фикстуры конфига)
    """
    service_config = deepcopy(service_config)
    service_config.current_paths_key = expected_tld
    return service_config
