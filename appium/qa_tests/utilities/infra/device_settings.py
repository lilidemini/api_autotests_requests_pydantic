import random
from data.devices import (
    mobile_device_data,
    tablet_device_data,
    mobile_device_mini_data,
    mobile_ios_device_data,
    mobile_no_stcky_below_border_screen_resolution_data,
    mobile_stcky_on_border_screen_resolution_data,
)
from data.infra_const import UA_POSTFIX
from data.user_agents.bots import GOOGLEBOT_USER_AGENT_MOBILE


def get_device_type(test_name):
    """
    Определение типа девайса и его ориентации по имени теста (в имени уже есть _mobile_):
    - tablet - включается мобильная эмуляция планшета
    - landscape - включается альбомная ориентация (для мобильного или планшета)
    - mobile_mini - включается мобильная эмуляция для устройства с маленьким экраном
    """

    if 'tablet' in test_name:
        device = tablet_device_data
    elif 'mobile_mini' in test_name:
        device = mobile_device_mini_data
    elif 'mobile_ios' in test_name:
        device = mobile_ios_device_data
    elif 'mobile_no_stcky_below_border_screen_resolution' in test_name:
        device = mobile_no_stcky_below_border_screen_resolution_data
    elif 'mobile_stcky_on_border_screen_resolution' in test_name:
        device = mobile_stcky_on_border_screen_resolution_data
    else:
        device = mobile_device_data
    portrait_orientation = False if 'landscape' in test_name else True
    return device, portrait_orientation


def get_device_settings(test_name):
    """
    Получение настроек девайса для первичного создания браузера
    """
    device_type, portrait = get_device_type(test_name)

    mobile_emulation = {
        'deviceMetrics': {
            'width': device_type.width if portrait else device_type.height,
            'height': device_type.height if portrait else device_type.width,
            'pixelRatio': device_type.pixel_ratio,
        },
        'userAgent': f'{device_type.user_agent} {UA_POSTFIX}',
    }

    return mobile_emulation


def set_device_orientation(driver, orientation='portrait'):
    """
    Установка ориентации браузера (portrait или landscape) и разрешения экрана
    под определенный тип девайса (мобильный или планшет)
    """
    device_type, portrait = get_device_type(driver.test_name)
    if not portrait:
        orientation = 'landscape'

    expected_width = device_type.width if portrait else device_type.height
    expected_height = device_type.height if portrait else device_type.width

    driver.set_window_size(expected_width, expected_height)

    metrics = {
        'mobile': True,
        'deviceScaleFactor': 1,
        'width': expected_width,
        'height': expected_height,
        'screenOrientation': {'type': f'{orientation}Primary', 'angle': 0},
    }
    driver.send(cmd='Emulation.setDeviceMetricsOverride', params=metrics)
    driver.add_autotests_user_agent_postfix(UA_POSTFIX)
    driver.set_window_size(expected_width, expected_height)


def set_user_agent_google_bot_mobile(config, driver):
    if config.LOCAL:
        driver.execute_cdp_cmd('Network.setUserAgentOverride', GOOGLEBOT_USER_AGENT_MOBILE)
    else:
        driver.send('Network.setUserAgentOverride', GOOGLEBOT_USER_AGENT_MOBILE)


def get_randomized_msk_location() -> tuple:
    """
    Генерация рандомных координатов внутри Москвы
    """
    latitute = round(random.uniform(55.62760, 55.83927), 5)
    longitude = round(random.uniform(37.38592, 37.80833), 5)
    return latitute, longitude


def set_device_geolocation(driver):
    """
    GAMESAUTOMATION-1023 - пробуем добавить геолокацию Москвы для браузера (для решения проблемы межнара в РФ сети)
    """
    latitude, longitude = get_randomized_msk_location()

    params = {'latitude': latitude, 'longitude': longitude, 'accuracy': 100}
    driver.send('Emulation.setGeolocationOverride', params)

    driver.execute_script(
        'navigator.geolocation.getCurrentPosition = function(success) { success({coords: {latitude: REPLACE_LAT, longitude: REPLACE_LONG}}); }'.replace(
            'REPLACE_LAT', str(latitude)
        ).replace(
            'REPLACE_LONG', str(longitude)
        )
    )
