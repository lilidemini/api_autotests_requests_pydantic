import allure
import pytest
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.currency.utils import skip_disable_adv_tariffs_choice
from locators.profile_page_locators import GamesProfilePageLocators
from data.accounts.games_account_data import YNDX_WITHOUT_ADS
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.profile_pages import ProfilePage
from data.games import GAME_FOR_PREROLL_TEST_ID, GAME_HEDGIES_APP_ID
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from utilities.currency.full_buy import enter_email_for_nologin
from utilities.metrika.request_and_metrika import get_metrika_logs
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_random_string_with_letters_digits
from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from utilities.infra.webdrivers import safe_add_allure_data_text
from utilities.login.login_user import login_user


@pytest.fixture
def final_search_for_adv_error(request, driver):
    """
    Фикстура, которая после упавшего теста собирает из логов adv_error и adv_no_content и печатает их в аллюр отчете
    """
    yield  # final step after test is run
    if request.session.testsfailed and driver.capabilities['browserName'] != 'MicrosoftEdge':
        # не можем получать performance логи в Edge
        logs = get_metrika_logs(driver)
        result_adv_errors = list()
        current_url = driver.current_url
        for log in logs:
            log_post_data = log.get('postData', str())
            if 'type=adv_error' in log_post_data or 'type=adv_no_content' in log_post_data:
                resulting_log = log_post_data.split(f'/*{current_url}')
                for separate_log in resulting_log:
                    if 'type=adv_error' in separate_log or 'type=adv_no_content' in separate_log:
                        result_adv_errors.append(separate_log)
        if result_adv_errors:
            safe_add_allure_data_text(
                header='Нашли в логах adv_error или adv_no_content',
                data='\n'.join(result_adv_errors),
            )


@pytest.fixture
def check_for_successful_session_prep(request, config, pytestconfig):
    """
    Фикстура, которая специально зафейлит тест на крауде или статике, если на последнем ретрае не удалось
    предподготовить сессию. Нужно для тестов с clid, которым нужна чистая сессия браузера
    """
    max_reruns = pytestconfig.getoption('reruns', default=0)
    if (
        config.ENV == 'crowdtest'
        and getattr(request.node, 'execution_count', False)
        and request.node.execution_count > max_reruns
        and not pytestconfig.getoption('session_prepared')
    ):
        pytest.fail(
            reason='После нескольких попыток не получилось успешно предподготовить сессию. '
            'Пожалуйста, перепроверьте тесткейс вручную!'
        )


@pytest.fixture
def open_catalogue_page(driver, config, lang: str, is_login: bool):
    """
    Фикстура открывает страницу каталога. Для управления авторизацией используется аргумент is_login
    """
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        if is_login:
            login_user(driver, lang=lang)
        return CataloguePage(driver)


@pytest.fixture
def open_profile_page(driver, config, lang, is_login):
    """
    Фикстура открывает страницу профиля. Для управления авторизацией используется аргумент is_login
    """
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL, lang=lang))
        if is_login:
            login_user(driver, lang=lang)
        return ProfilePage(driver)


@pytest.fixture
def open_game_with_preroll_interstitial(driver, config):
    """
    Фикстура открывает игру с preroll рекламой. В url передается дебаг-параметр и fake-geo (только для testing).
    Первое, что отображается после фикстуры - preroll реклама.
    """
    url_to_go = (
        ServiceURLBuilder(config)
        .set_game_path(GAME_FOR_PREROLL_TEST_ID)
        .set_lang_query_params('ru')
        .add_query_params(params={'debug-mode': 1, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT})
        .build()
    )
    with allure.step('Открытие страницы игры'):
        driver.get(url_to_go)
    with allure.step('Проверка, что страница с игрой открылась'):
        game_page = GamePage(driver)
    return game_page


@pytest.fixture
def login_and_disable_ads(driver, config, lang):
    account = YNDX_WITHOUT_ADS
    with allure.step('Открытие страницы профиля в незалогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
    with allure.step(f'Авторизация юзером {account} для покупки отключения рекламы'):
        login_user(driver, lang=lang, yandex_account=account)
        profile_page = ProfilePage(driver)
    with allure.step('Отключение рекламы'):
        if driver.find_elements(*GamesProfilePageLocators.ADV_DISABLE_BANNER):
            allure.step('Реклама уже отключена')
        elif driver.find_elements(*GamesProfilePageLocators.ADV_DISABLE_BUTTON):
            adv_disable_button = profile_page.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BUTTON)
            adv_disable_button.click()
            skip_disable_adv_tariffs_choice(driver)
            buy_button = profile_page.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BUY_BUTTON)
            try:
                buy_button.click()
                profile_page.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BANNER)
            except (TimeoutException, ElementClickInterceptedException):
                pytest.fail(
                    f'Нет возможности отключить бесплатно рекламу для специального аккаунта "{account}", '
                    f'нужно проверить наличие аккаунта, количество доступных янов и обратиться к бекенд разработке.'
                )
        else:
            pytest.fail('Нет кнопки отключения рекламы или баннера о действующем отключении.')


@pytest.fixture
def catalogue_page_under_children_account(driver, config, user) -> CataloguePage:
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    with allure.step(f'Логин под детским аккаунтом {str(user.max_age)}+'):
        login_user(driver, yandex_account=user)
    with allure.step('Инициализация страницы каталога'):
        return CataloguePage(driver)


@pytest.fixture
def refill_popup(driver, config, is_login, use_igames_cookie, lang):
    """
    Фикстура открывает окно пополнения баланса в каталоге специально подготовленным пользователем:
    is_login - bool, в случае True prepare_user_for_currency() выберет рандомного пользователя
    use_igames_cookie - bool, в случае True prepare_user_for_currency() подставит рандомную igames куку.
    Для незалогина без igames куки будет требоваться ручной ввод email в окне пополнения
    """
    prepare_user_for_currency(driver, config, lang, is_login, use_igames_cookie)

    disable_partner_tooltip(driver, lang)

    currency_popup = CataloguePage(driver).open_balance_popup()
    balance_modal = currency_popup.open_modal_balance(is_login=is_login)
    if not is_login and not use_igames_cookie:
        email = f'autotests{get_random_string_with_letters_digits(length=10)}@yandex.ru'
        enter_email_for_nologin(driver, email=email)
    return balance_modal


@pytest.fixture
def open_random_game_from_catalogue(driver, config) -> GamePage:
    """Фикстура открывает рандомную игру из каталога и переключает вкладку на страницу игры"""

    driver.get(config.start_url())
    catalogue_page = CataloguePage(driver)
    catalogue_page.open_random_game()
    catalogue_page.switch_to_window(-1)
    return GamePage(driver)


@pytest.fixture
def catalogue_page_with_hiding_currency(driver, config, lang, open_catalogue_page):
    """
    Фикстура открывает страницу каталога с флагом hide_portal_currency
    """
    with allure.step('Открытие страницы каталога с флагом hide_portal_currency'):
        driver.get(config.start_url(lang, params={'flags': '{"hide_portal_currency": true}'}))
        return CataloguePage(driver)


@pytest.fixture
def game_page_with_hiding_currency(driver, config, lang, open_catalogue_page):
    """
    Фикстура открывает страницу игры 1212 с флагом hide_portal_currency
    """
    with allure.step('Открытие страницы игры Ежики с флагом hide_portal_currency'):
        driver.get(
            config.start_url(lang, game_id=GAME_HEDGIES_APP_ID, params={'flags': '{"hide_portal_currency": true}'})
        )
        return GamePage(driver)
