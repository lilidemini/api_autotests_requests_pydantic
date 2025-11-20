import allure

from data.accounts.admin_account_data import ADMIN_PROMO_ADS
from utilities.common.local_storage import LocalStorage


class AdminDirectHelper:
    def __init__(self, config):
        self._config = config
        self._admin_token = config.ADMIN_TOKEN
        assert self._admin_token, 'ADMIN_TOKEN for autotests not presented!'

    @allure.step('Добавление в LocalStorage данных для черновика с промокампанией')
    def add_data_for_draft_with_promo_campaign(self, driver):
        ls = LocalStorage(driver)
        ls.set('d_test_vis', '1')
        ls.set('d_test_login', ADMIN_PROMO_ADS.login)
        ls.set('d_token_expire_at', '24635174000')
        ls.set('d_token', self._admin_token)
        ls.set('d_test_api', 'https://api.test.direct.yandex.ru:14443')
        ls.set('d_test_url', 'https://test.direct.yandex.ru')
        ls.set('promo-tab-redesign-enabled', 'true')
