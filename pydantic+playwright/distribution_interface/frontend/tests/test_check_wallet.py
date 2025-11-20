import allure
import pytest

from common.frontend.pages.onboarding_page import OnboardingPage
from common.statistics.helpers.basic_stats import BasicStats
from common.statistics.test_data.tables import TablesData

from distribution_interface.frontend.pages.contracts_page import ContractsPage
from distribution_interface.frontend.pages.statistics_page import StatisticsPage


@allure.id(815237)
@allure.title("[UI] Отображение кошелька на {lang} языке")
@pytest.mark.parametrize(
    ("test_data", "lang"), [(TablesData.MARKET, "ru"), (TablesData.TAXI, "en")],
)
def test_check_wallet(get_registered_user_with_statistics, test_data, lang, page):
    api_client, login = get_registered_user_with_statistics
    wallet = BasicStats(api_client=api_client, fake_login=login).get_wallet_value()
    OnboardingPage(page=page, lang=lang) \
        .open_page() \
        .check_wallet_value(value=wallet)
    StatisticsPage(page=page, lang=lang) \
        .open_page() \
        .check_wallet_value(value=wallet)
    ContractsPage(page=page, lang=lang) \
        .open_page() \
        .check_wallet_value(value=wallet)
