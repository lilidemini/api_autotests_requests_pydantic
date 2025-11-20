import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES
from pages.game_pages import GamePage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import check_redirect, define_verify
from utilities.common.skip_testing_entity import skip_test_by_env

EXPECTED_STATUS_CODE_REDIRECT = 302
EXPECTED_STATUS_CODE_SUCCESS = 200
params = {'flags': '{"app_sef_url_enabled":true}'}

game_without_slug_id = '222031'
game_with_slug_id = '469598'
correct_slug = 'burn-the-road'
incorrect_slug = 'tyui'
incorrect_slug_for_game_with_slug = 'burn-road'

REASON_MESSAGE = (
    'Данный тест не проходится на крауде и крауд-пулл стендах из-за множественных и непредсказуемых '
    'промежуточных редиректов паспорта при открытии стенда'
)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'test_name,current_url,expected_url,expected_status',
    [
        (
            'без слага не происходит редирект при корректном URL',
            f'{game_without_slug_id}',
            f'/{game_without_slug_id}',
            EXPECTED_STATUS_CODE_SUCCESS,
        ),
        (
            'без слага происходит редирект при неправильном URL с некорректным слагом',
            f'{incorrect_slug}-{game_without_slug_id}',
            f'/{game_without_slug_id}',
            EXPECTED_STATUS_CODE_REDIRECT,
        ),
        (
            'со слагом и правильным URL не происходит редирект',
            f'{correct_slug}-{game_with_slug_id}',
            f'/{correct_slug}-{game_with_slug_id}',
            EXPECTED_STATUS_CODE_SUCCESS,
        ),
        (
            'со слагом происходит редирект при неправильном URL с отсутствием слага',
            f'{game_with_slug_id}',
            f'/{correct_slug}-{game_with_slug_id}',
            EXPECTED_STATUS_CODE_REDIRECT,
        ),
        (
            'со слагом происходит редирект при неправильном URL с некорректным слагом',
            f'{incorrect_slug_for_game_with_slug}-{game_with_slug_id}',
            f'/{correct_slug}-{game_with_slug_id}',
            EXPECTED_STATUS_CODE_REDIRECT,
        ),
    ],
    ids=[
        'without_slug_correct_url',
        'without_slug_incorrect_url',
        'with_slug_correct_url',
        'with_slug_incorrect_url_without_slug',
        'with_slug_incorrect_url_with_incorrect_slug',
    ],
)
@allure.description('Проверка редиректов URL при поддержке slug')
@allure.severity(severity_level='CRITICAL')
def test_url_redirects_app_with_slug(
    driver, config, lang, platform, test_name, current_url, expected_url, expected_status
):
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    full_expected_url = driver.service_config.paths.app + expected_url
    with allure.step(f'Проверяем, что для игр {test_name}'):
        url = (
            ServiceURLBuilder(config)
            .set_game_path(current_url)
            .set_lang_query_params(lang)
            .add_query_params(params=params)
            .build()
        )
        driver.get(url)
        game_page = GamePage(driver)
        game_page.wait_string_in_url(full_expected_url)
        check_redirect(url, expected_status_code=expected_status, verify=define_verify(config))
