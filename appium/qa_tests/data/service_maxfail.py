from data.services_config_data import ServiceNames


DEFAULT_GLOBAL_MAXFAIL_COUNT = 200
DEFAULT_ADMIN_MAXFAIL_COUNT = 20

EXPECTED_SERVICE_MAXFAIL_RU = {
    ServiceNames.YANDEX: 200,
    ServiceNames.PLAYHOP: 150,
    ServiceNames.ALLWEBGAMES: 100,
    ServiceNames.JUEGOCASA: 100,
    ServiceNames.WOWSPIELE: 100,
    ServiceNames.GAMETOK: 20,
    ServiceNames.YANGO: 20,
}


EXPECTED_SERVICE_MAXFAIL_PROXY = {
    ServiceNames.YANDEX: 50,
    ServiceNames.PLAYHOP: 40,
    ServiceNames.ALLWEBGAMES: 30,
    ServiceNames.JUEGOCASA: 30,
    ServiceNames.WOWSPIELE: 30,
    ServiceNames.GAMETOK: 10,
    ServiceNames.YANGO: 20,
}
