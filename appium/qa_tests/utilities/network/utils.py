import allure


def get_network_settings(offline_mode: bool):
    return (
        'Network.emulateNetworkConditions',
        {'offline': offline_mode, 'latency': 0, 'downloadThroughput': 0, 'uploadThroughput': 0},
    )


@allure.step('Установка оффлайн-режима в положение {offline_mode}')
def set_network_connection(driver, config, offline_mode=False):
    """
    Метод позволяет управлять настройкой 'offline' в методе get_network_settings.
    Устанавливает интернет-соединение в режиме 'offline' или 'online'.
    По умолчанию установлен режим 'online', то есть offline_mode=False.
    Для локального запуска использует execute_cdp_cm, для остальных запусков (через SW, например)
    использует send, что позволяет свободно запускать тесты, использующие этот метод в любом режиме.

    Аргументы:
    offline_mode -- включает режим offline, если True.
    """
    network_settings = get_network_settings(offline_mode)
    if config.LOCAL:
        driver.execute_cdp_cmd(*network_settings)
    else:
        driver.send(*network_settings)
