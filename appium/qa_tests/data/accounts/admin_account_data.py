from data.accounts.base_accounts_data import YandexAccount
from data.accounts.games_account_data import PASSWORD

LOGIN_ADMIN_NEW_DEV = 'yndx-admin-new-dev-account'
LOGIN_ADMIN_OLD_DEV = 'games.autotests.dev.old.prest'
LOGIN_TRY = 'games.autotests.try'

LOGIN_ADMIN_ACCOUNT = 'yndx-games-admin-account'
LOGIN_ADMIN_ACCOUNT_PASS = 'MWAtcjwiCFQkHmRdPSZO'

LOGIN_ADMIN_PROMO_ADS = 'do-it-yourself-yndx'
LOGIN_ADMIN_PROMO_ADS_PASS = 'MWAtcjwiCFQkHmRdPSZO'

LOGIN_ADMIN_SCOPES_OWNER = 'yndx-test-gamesauto-owner'
LOGIN_ADMIN_SCOPES_ADMIN = 'yndx-test-gamesauto-admin'
LOGIN_ADMIN_SCOPES_DEVELOPER = 'yndx-test-gamesauto-dev'
LOGIN_ADMIN_SCOPES_MANAGER_ADS = 'yndx-test-gamesauto-mngr-ads'
LOGIN_ADMIN_SCOPES_MANAGER_APPS = 'yndx-test-gamesauto-mngr-apps'
LOGIN_ADMIN_SCOPES_SUPPORT = 'yndx-test-gamesauto-support'
LOGIN_ADMIN_SCOPES_REVENUE = 'yndx-test-gamesauto-revenue'
LOGIN_ADMIN_SCOPES_PASS = 'PH4YM1Y3XRUD'


# ========================================================================
# ========================================================================


ADMIN_NEW_DEV = YandexAccount(login=LOGIN_ADMIN_NEW_DEV, password=LOGIN_ADMIN_PROMO_ADS_PASS)
ADMIN_OLD_DEV = YandexAccount(login=LOGIN_ADMIN_OLD_DEV, password=PASSWORD)
ADMIN_TRY = YandexAccount(login=LOGIN_TRY, password=PASSWORD)

ADMIN_ACCOUNT = YandexAccount(login=LOGIN_ADMIN_ACCOUNT, password=LOGIN_ADMIN_ACCOUNT_PASS)

ADMIN_PROMO_ADS = YandexAccount(login=LOGIN_ADMIN_PROMO_ADS, password=LOGIN_ADMIN_PROMO_ADS_PASS)

ADMIN_SCOPE_OWNER = YandexAccount(login=LOGIN_ADMIN_SCOPES_OWNER, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_ADMIN = YandexAccount(login=LOGIN_ADMIN_SCOPES_ADMIN, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_DEVELOPER = YandexAccount(login=LOGIN_ADMIN_SCOPES_DEVELOPER, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_MANAGER_ADS = YandexAccount(login=LOGIN_ADMIN_SCOPES_MANAGER_ADS, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_MANAGER_APPS = YandexAccount(login=LOGIN_ADMIN_SCOPES_MANAGER_APPS, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_SUPPORT = YandexAccount(login=LOGIN_ADMIN_SCOPES_SUPPORT, password=LOGIN_ADMIN_SCOPES_PASS)
ADMIN_SCOPE_REVENUE = YandexAccount(login=LOGIN_ADMIN_SCOPES_REVENUE, password=LOGIN_ADMIN_SCOPES_PASS)
