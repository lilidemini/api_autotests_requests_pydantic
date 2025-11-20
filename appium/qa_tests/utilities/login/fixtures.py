import uuid

import pytest

from data.accounts.base_accounts_data import YandexAccount
from data.accounts.tus2_const import PassportEnv
from data.services_config_data import ServiceNames
from utilities.api_helpers.tus2_helper import TUS2APIHelper


@pytest.fixture
def temporary_account(config) -> YandexAccount:
    """
    Фикстура создает однодневного Яндекс пользователя.
    В конце теста удаляем этого пользователя.
    """
    if config.GAMES_SERVICE != ServiceNames.YANDEX:
        yield
        return

    current_env = PassportEnv.TESTING if config.ENV in ['testing', 'prestable'] else PassportEnv.PRODUCTION
    login = f'yndx-temp-{uuid.uuid4().hex[:16]}'
    tus_client = TUS2APIHelper(passport_env=current_env)
    user = tus_client.create_one_day_account(login=login)

    yield user

    tus_client.post_delete_account(user.uid)
