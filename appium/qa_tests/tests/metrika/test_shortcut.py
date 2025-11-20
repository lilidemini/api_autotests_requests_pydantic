import allure
import pytest

from mapping.metrika.shortcut_mapping import (
    test_metrika_no_ads_onboarding_accepted_event_mapping,
    test_metrika_no_ads_onboarding_rejected_event_mapping,
)
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import ServiceNames
from utilities.metrika.request_and_metrika import get_log_by_regex


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_metrika_no_ads_onboarding_accepted_event_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_mobile_metrika_no_ads_onboarding_accepted_event(driver, config, lang, interstitial_promo_onboarding):
    assert get_log_by_regex(driver, post_data_pattern='type=shortcut_popup_show/popup_source=no_adv.*?bundle=mobile')
    interstitial_promo_onboarding.click_onboarding_btn()
    assert get_log_by_regex(
        driver,
        post_data_pattern='type=shortcut_popup_click/popup_source=no_adv/.*?result=accepted/.*?bundle=mobile',
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip onboarding
@allure.description(test_metrika_no_ads_onboarding_rejected_event_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_mobile_metrika_no_ads_onboarding_rejected_event(driver, config, lang, platform, interstitial_promo_onboarding):
    interstitial_promo_onboarding.close_onboarding()
    assert get_log_by_regex(
        driver,
        post_data_pattern='type=shortcut_popup_click/popup_source=no_adv/.*?result=rejected/.*?bundle=mobile',
    )
