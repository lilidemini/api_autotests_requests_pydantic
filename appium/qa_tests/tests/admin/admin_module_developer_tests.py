import re
import time
import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.admin.application_page import (
    AppPageTabMetricsInap,
    AppPageTabPurchasesWithoutPurchases,
    AppPageTabPurchasesWithPurchases,
    AppPageTabAds,
    AppPageTabLeaderboards,
    AppPageTabReviews,
    AppPageTabSettings,
    AppPageMetricsTab,
    AppPagePromotionsTab,
    AppPagePublishDraft,
    AppPageApplicationPanelTab,
    EditingNewPromoCampaign,
    EditingCreatedPromoCampaign,
    AppPageABTestIcons,
    AppPageFrame,
    EditingABExperimentsPage,
    AppPageExperimentCreationPage,
    AppPageBuildsExp,
    AppPageEditingBuildExperiments,
)
from pages.admin.linked_accounts_page import LinkedAccountsPage
from pages.admin.main_page import MainPage, UserMenu, CommonAdminApplicationsPage
from pages.admin.draft_page import DraftPage, EditingDraftMethods
from pages.admin.new_draft_page import NewDraftPage
from pages.admin.profile_page import ProfilePage, NewProfileDocumentsTab, NewProfilePage
from pages.admin.scopes_page import ScopesPage
from utilities.common.skip_testing_entity import skip_test_by_env
from data.admin_data import DraftStatus
from utilities.api_helpers.admin_autotests_handlers import AdminAutotestsAPIHelper
from data.accounts.admin_account_data import (
    ADMIN_NEW_DEV,
    ADMIN_TRY,
    ADMIN_PROMO_ADS,
    ADMIN_SCOPE_OWNER,
    ADMIN_SCOPE_ADMIN,
    ADMIN_SCOPE_DEVELOPER,
    ADMIN_SCOPE_MANAGER_ADS,
    ADMIN_SCOPE_MANAGER_APPS,
    ADMIN_SCOPE_SUPPORT,
    ADMIN_SCOPE_REVENUE,
    ADMIN_ACCOUNT,
)
from data.services_config_data import ServiceNames
from locators.admin_dev_page_locators import (
    AdminDevPageApplicationsDraftLocators,
    AdminDevPageEducationLocators,
    AdminDevPageChatLocators,
    AdminDevPageUserMenuLocators,
    AdminDraftPageApplicationPanelLocators,
    AdminDraftPageUploadFiles,
    AdminDraftPagePublishedDraftLocators,
    AdminDraftPagePromoCampaignLocators,
    AdminFlagsTabLocators,
    AdminDraftPageFrameLocators,
    AdminMetricsLocators,
    AdminExperimentsTabLocators,
    AdminDraftPageApplicationPurchasesTabLocators,
    AdminDraftPagePlatformsForDevLocators,
    AdminDraftPageApplicationPromotionsTabLocators,
    AdminDraftPageGameTranslationLocators,
    AdminScopesLocators,
    AdminDraftPageABExperimentLaunch,
    AdminDraftPageApplicationLeaderboardsTabLocators,
    AdminDraftPageApplicationMetricsInapTabLocators,
)

from pages.base_pages import BasePage
from utilities.common.utils import (
    upload_file,
    clear_textarea,
    clear_input,
    insert_data_into_locator,
)
from utilities.admin_methods.admin_methods import (
    open_draft_tab,
    check_draft_availability,
    login_dev_with_draft,
    login_admin_with_draft,
    stop_promo_campaign,
    add_text_for_input_in_draft_with_promo,
    click_random_draft,
    clear_draft_inputs,
    check_draft_availability_for_delete,
    check_accept_eu_offer_for_profile_and_applications_pages,
    search_app,
    filtration_apps,
    launch_ab_experiment,
    cancel_experiment_moderation,
    disable_draft_filtering,
    accept_offer_for_eu,
    create_app,
    check_uploaded_materials,
    click_draft_tab,
    click_ab_tab,
    click_build_exp_tab,
    remove_active_request_for_ab_build,
)
from utilities.admin_methods.admin_direct_helper import AdminDirectHelper
from utilities.common.utils import get_random_string_with_letters
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Вход в админку на странице создания аккаунта разработчика')
@allure.severity(severity_level='NORMAL')
def test_enter_admin_console(driver, config):
    driver.get(config.ADMIN_URL)
    login_user(driver, yandex_account=ADMIN_NEW_DEV)
    driver.get(config.ADMIN_URL)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов на страницы создания аккаунта разработчика')
@allure.severity(severity_level='NORMAL')
def test_find_elements_page_create_dev(driver, config):
    driver.get(config.ADMIN_URL)
    login_user(driver, yandex_account=ADMIN_TRY)
    driver.get(config.ADMIN_URL)
    new_admin_page = NewDraftPage(driver)
    soft = SoftAsserts()
    new_admin_page.soft_check_elements_on_new_dev_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Открытие админки на странице всех приложений')
@allure.severity(severity_level='NORMAL')
def test_enter_admin_console_with_draft(driver, config):
    driver.get(config.ADMIN_URL)
    login_dev_with_draft(driver, config)
    driver.get(config.ADMIN_URL)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов на странице всех приложений')
@allure.severity(severity_level='NORMAL')
def test_find_elements_on_apps_page(driver, config):
    driver.get(config.ADMIN_URL)
    login_dev_with_draft(driver, config)
    driver.get(config.ADMIN_URL)
    admin_page = MainPage(driver)
    admin_page.open_dropdown_menu_in_header()
    soft = SoftAsserts()
    admin_page.soft_check_common_elements_on_dev_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в черновике')
@allure.severity(severity_level='NORMAL')
def test_find_elements_page_dev_application_draft(driver, config):
    base_page = open_draft_tab(driver, config, tab='#application-info-draft')
    check_draft_availability(base_page)
    clear_draft_inputs(base_page)
    admin_app_draft = DraftPage(driver)
    soft = SoftAsserts()
    admin_app_draft.soft_check_common_elements_on_app_draft_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в черновике + валидация')
@allure.severity(severity_level='NORMAL')
def test_validation_of_text_fields(driver, config):
    base_page = open_draft_tab(driver, config, tab='#application-info-draft')
    check_draft_availability(base_page)
    clear_draft_inputs(base_page)
    draft_page = DraftPage(driver)
    with allure.step(
        'Отправка тестового текста с допустимым количеством символов в каждое поле c валидацией из списка'
    ):
        blocks_with_validation = [
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_DEVELOPER_COMMENT_INPUT_FIELD
            ),
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD
            ),
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD
            ),
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD
            ),
        ]
    for block in blocks_with_validation:
        valid_string = get_random_string_with_letters(length=100)
        block.send_keys(valid_string)
    with allure.step(
        'Проверка, что валидация для текстовых полей работает (атрибуты maxlength под текстовыми полями с валидацией - стали черными)'
    ):
        find_locator_validation = draft_page.get_visible_elements(
            AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_VALIDATION_LOCATOR
        )
        number_of_elements = len(find_locator_validation)
        assert number_of_elements == 4, f'Ожидали валидацию четырех полей, получили: {number_of_elements}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Метрики" без данных')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_metrics_tab_with_empty_data(driver, config):
    with allure.step('Открытие таба "Метрики"'):
        open_draft_tab(driver, config, tab='#metrics')
    with allure.step('Проверка, что в табе отображается фоллбек'):
        page = BasePage(driver)
        page.wait_for_complete_page_load()
        page.get_visible_element(AdminMetricsLocators.METRICS_FALLBACK, timeout=10.0)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Метрики покупок" без данных')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_metrics_inap_with_empty_data(driver, config):
    with allure.step('Открытие таба "Метрики покупок"'):
        open_draft_tab(driver, config, tab='#inapp')
    with allure.step('Проверка, что в табе отображается алерт'):
        page = BasePage(driver)
        page.wait_for_complete_page_load()
        page.get_visible_element(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_ALERT, timeout=10.0)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения и работы компонентов таба "Метрики покупок" в админке')
@allure.severity(severity_level='NORMAL')
def test_check_tab_metrics_inap(driver, config):
    with allure.step('Открытие таба "Метрики покупок"'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_APPLICATION_DRAFT_PAGE_METRICS_INAP_TAB)
        metrics_inap_tab = AppPageTabMetricsInap(driver)
    soft = SoftAsserts()
    with allure.step('Проверка основных элементов в табе "Метрики"'):
        metrics_inap_tab.soft_check_common_elements_on_draft_purchases_tab_metrics_inap(soft_assert=soft)
        soft.assert_all()
    with allure.step('Проверка основных элементов в табе "Отчет"'):
        metrics_inap_tab.element_clickable(
            AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_REPORT_TAB
        ).click()
        metrics_inap_tab.soft_check_common_elements_on_draft_purchases_tab_metrics_inap_report(soft_assert=soft)
        soft.assert_all()
    with allure.step('Проверка основных элементов в табе "Транзакции"'):
        metrics_inap_tab.element_clickable(
            AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TRANSACTIONS_TAB
        ).click()
        metrics_inap_tab.soft_check_common_elements_on_draft_purchases_tab_metrics_inap_transactions(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Инап-покупки" в приложении без созданных покупок')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_purchases_without_purchases(driver, config):
    with allure.step('Открытие таба "Инап-покупки"'):
        open_draft_tab(driver, config, tab='#application-purchases')
        purchase_tab = AppPageTabPurchasesWithoutPurchases(driver)
    soft = SoftAsserts()
    with allure.step('Проверка основных элементов в табе "Инап-покупки" без покупок'):
        if 'testing' in config.ENV and 'pull-' not in config.ADMIN_URL:
            # на общем тестинге https://admin.games-test.yandex.ru/console/ у нас нет кнопки "Подключить монетизацию" у игр, где нет покупок, поэтому нужно отдельное условие для кнопки
            locator_purchases_button = AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_BUTTON_PLUS
        else:
            locator_purchases_button = AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_BUTTON_CREATE
        purchase_tab.soft_check_common_elements_on_draft_purchases_tab_purchase_without_inap(
            locator_purchases_button, soft_assert=soft
        )
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Инап-покупки" в приложении (например, в 1212!) с покупками')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_purchases_with_purchases(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
    login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
    with allure.step('Открытие таба "Инап-покупки" на табе "Инап" в игре 1212!'):
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    soft = SoftAsserts()
    purchase_tab.soft_check_common_elements_on_draft_purchases_tab_purchase(soft_assert=soft)
    soft.assert_all()
    with allure.step('Проверка кнопок на скачивание таблиц в табе "Инап-покупки"'):
        purchase_tab.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_BUTTON_MORE).click()
        purchase_tab.soft_check_common_buttons_on_draft_purchases_tab_purchase(soft_assert=soft)
        soft.assert_all()
    with allure.step('Проверка основных элементов в табе Настройки'):
        purchase_tab.switch_to_settings_tab()
        purchase_tab.soft_check_common_elements_on_draft_purchases_tab_settings(soft_assert=soft)
        soft.assert_all()
    with allure.step('Проверка основных элементов в табе Цены в странах и регионах'):
        purchase_tab.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_PRICES_TAB).click()
        purchase_tab.soft_check_common_elements_on_draft_purchases_tab_prices(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка открытия и закрытия окна инапа в 1212!')
@allure.severity(severity_level='NORMAL')
def test_open_and_close_inap_window(driver, config):
    with allure.step('Открытие таба "Инап-покупки" в игре 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    purchase_tab.open_inap()
    purchase_tab.close_inap_by_click_cancel_button()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка добавление покупки и ее удаление в 1212!')
@allure.severity(severity_level='NORMAL')
def test_submit_and_delete_inap(driver, config):
    with allure.step('Открытие таба "Инап-покупки" в игре 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    purchase_tab.delete_active_inap()
    purchase_tab.submit_inap()
    purchase_tab.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка загрузки иконки у покупки и ее удаление в 1212!')
@allure.severity(severity_level='NORMAL')
def test_upload_delete_icon_inap(driver, config):
    with allure.step('Открытие таба "Инап-покупки" в копии игры 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES_2)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    purchase_tab.delete_active_inap()
    purchase_tab.submit_inap()
    with allure.step('Открытие окна покупки и загрузка/удаление иконки'):
        purchase_tab.open_inap_by_click_in_table(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP)
        purchase_tab.upload_icon_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_WINDOW_ICON_UPLOAD_BUTTON)
        purchase_tab.delete_icon_inap()
        purchase_tab.close_inap_by_click_submit_button()
    purchase_tab.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка загрузки дефолтной иконки у всех покупок в 1212!')
@allure.severity(severity_level='NORMAL')
def test_upload_delete_default_icon_inap(driver, config):
    with allure.step('Открытие таба "Инап-покупки" в игре 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    with allure.step('Подготовка таба к тесту'):
        purchase_tab.prepare_tab_without_default_icon()
        purchase_tab.delete_active_inap()
    with allure.step('Подсчет иконок покупок в таблице до создания нового инапа и загрузки дефолтной иконки'):
        current_count_icons = purchase_tab.get_len_inap()
    with allure.step('Загрузка дефолтной иконки'):
        purchase_tab.switch_to_settings_tab()
        purchase_tab.upload_icon_inap(
            AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_DEFAULT_ICON_UPLOAD_BUTTON
        )
        with allure.step('Возврат в таб Инап и проверка, что алерта нет (т е дефолтная иконка загружена)'):
            purchase_tab.switch_to_inap_tab()
            purchase_tab.element_invisible(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_ALERT_DEFAULT_ICON)
    with allure.step('Подсчет иконок покупок в таблице после загрузки дефолтной иконки'):
        default_count_icons_len = purchase_tab.get_len_inap()
    purchase_tab.submit_inap()
    with allure.step(
        'Подсчет иконок покупок в таблице после создания нового инапа и проверка, что на 1 иконку стало больше'
    ):
        new_count_icons_len = purchase_tab.get_len_inap()
        assert (
            new_count_icons_len == default_count_icons_len + 1
        ), f'Ожидалось {default_count_icons_len + 1} иконок, найдено {default_count_icons_len}'
    with allure.step('Удаление дефолтной иконки'):
        purchase_tab.switch_to_settings_tab()
        purchase_tab.delete_icon_inap()
    purchase_tab.switch_to_inap_tab()
    with allure.step(
        'Подсчет иконок покупок в таблице после удаления дефолтной иконки и проверка, что иконок было столько же сколько до проверки'
    ):
        new_count_icons_without_default_icon = purchase_tab.get_len_inap()
        assert (
            new_count_icons_without_default_icon == current_count_icons
        ), f'Ожидалось {current_count_icons} иконок, найдено {new_count_icons_without_default_icon} иконок'
    purchase_tab.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка групповой загрузки инапов (например, в 1212!) с покупками')
@allure.severity(severity_level='NORMAL')
def test_upload_csv_inap(driver, config):
    with allure.step('Открытие таба "Инап-покупки" в копии игры 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION_WITH_PURCHASES_2)
        purchase_tab = AppPageTabPurchasesWithPurchases(driver)
    purchase_tab.upload_csv()
    with allure.step('Удаление покупок, которые только что загрузили'):
        purchase_tab.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP1_FROM_CSV)
        purchase_tab.delete_inap(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB_INAP2_FROM_CSV)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Рекламе" для новой игры')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_ads_for_new_draft(driver, config):
    with allure.step('Открытие таба "Реклама"'):
        open_draft_tab(driver, config, tab='#ads')
        tab_ads = AppPageTabAds(driver)
    tab_ads.check_block_rsy_statistics()
    soft = SoftAsserts()
    tab_ads.soft_check_common_elements_on_ads_tab(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Рекламе" для игры с подключенной монетизацией (например, 1212!)')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_ads_for_app_with_monetization(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
    login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
    with allure.step('Открытие таба "Реклама" в игре 1212!'):
        driver.get(config.ADMIN_URL_DRAFT_APP_WITH_MONETIZATION)
        tab_ads = AppPageTabAds(driver)
    tab_ads.check_block_rsy_statistics()
    soft = SoftAsserts()
    tab_ads.soft_check_common_elements_on_ads_tab(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Лидерборды"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_leaderboards(driver, config):
    with allure.step('Открытие таба "Лидерборды"'):
        open_draft_tab(driver, config, tab='#leaderboards')
        leaderboards_tab = AppPageTabLeaderboards(driver)
    soft = SoftAsserts()
    leaderboards_tab.soft_check_common_elements_on_leaderboard_tab(soft_assert=soft)
    soft.assert_all()
    with allure.step('Проверка, что для лидербордов добавляются локализованные названия'):
        for button in leaderboards_tab.get_all_add_localization_buttons():
            element_locale = re.sub(r'[^A-Za-z]+', '', button.text)
            button.click()
            time.sleep(0.1)
            field_title_locator = insert_data_into_locator(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARD_TITLE_PER_LOCALE, element_locale
            )
            leaderboards_tab.get_visible_element(field_title_locator)
            field_input_locator = insert_data_into_locator(
                AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARD_TITLE_INPUT_PER_LOCALE, element_locale
            )
            leaderboards_tab.get_visible_element(field_input_locator)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Промоакции"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_promotions(driver, config):
    with allure.step('Открытие таба "Промоакции"'):
        open_draft_tab(driver, config, tab='#application-promotions')
    with allure.step('Проверка, что в табе кнопка "Создать промоакцию" кликабельна'):
        BasePage(driver).element_clickable(
            AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Отзывы"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_reviews(driver, config):
    with allure.step('Открытие таба "Отзывы"'):
        open_draft_tab(driver, config, tab='#application-reviews')
        tab_review = AppPageTabReviews(driver)
    soft = SoftAsserts()
    tab_review.soft_check_common_elements_on_tab_reviews(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Настройки"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_settings(driver, config):
    with allure.step('Открытие таба "Настройки"'):
        open_draft_tab(driver, config, tab='#settings')
        tab_settings = AppPageTabSettings(driver)
    soft = SoftAsserts()
    tab_settings.soft_check_common_elements_on_settings_tab(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Профиль"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_on_profile_page(driver, config):
    with allure.step('Открытие страницы профиля в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        admin_dev_page = MainPage(driver)
        admin_dev_page.click_profile_button()
        admin_dev_page_profile_page = ProfilePage(driver)
    soft = SoftAsserts()
    admin_dev_page_profile_page.soft_check_common_elements_on_profile_page(soft_assert=soft)
    soft.assert_all()
    admin_dev_page_profile_page.check_profile_page_elements(admin_dev_page_profile_page)
    admin_dev_page_profile_page.check_switch_dark_theme()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск локаторов в табе "Пользователи и доступ"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_on_linked_accounts_page(driver, config):
    with allure.step('Открытие страницы Пользователи и доступ в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        admin_dev_page = MainPage(driver)
        admin_dev_page.open_dropdown_menu_in_header()
        admin_dev_page.click_linked_accounts_button()
        admin_dev_page_linked_accounts_page = LinkedAccountsPage(driver)
    soft = SoftAsserts()
    admin_dev_page_linked_accounts_page.soft_check_common_elements_on_linked_accounts_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка редиректа на страницу обучения')
@allure.severity(severity_level='NORMAL')
def test_check_redirect_to_education_page(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        admin_dev_page = MainPage(driver)
        admin_dev_page.open_dropdown_menu_in_header()
        admin_url = driver.current_url
    with allure.step(
        'Проверка, что по клику на "Обучение" - осуществляется переход на внешнюю страницу с обучающими материалами'
    ):
        education_link = admin_dev_page.element_clickable(AdminDevPageEducationLocators.EDUCATION_PAGE_CLICK)
        education_link.click()
        admin_dev_page.switch_to_window(1)
        external_url = driver.current_url
        assert (
            admin_url not in external_url
        ), 'По клику на кнопку "Обучение" в админке ожидали открытия внешнего сайта, но все еще видим админку'
    with allure.step('Проверка, что по ссылке НЕ попадаем на 404 страницу'):
        admin_dev_page.element_invisible(AdminDevPageEducationLocators.EDUCATION_PAGE_404)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка открытия мессенджера')
@allure.severity(severity_level='NORMAL')
def test_check_the_opening_of_the_support_chat(driver, config):
    with allure.step('Открытие админки'):
        base_page = open_draft_tab(driver, config)
    with allure.step('Проверка открытия чата поддержки'):
        support_chat = base_page.element_clickable(AdminDevPageChatLocators.CHAT_BUTTON)
        support_chat.click()
        BasePage(driver).get_visible_element(AdminDevPageChatLocators.CHAT_POPUP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка открытия меню')
@allure.severity(severity_level='NORMAL')
def test_check_user_menu(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        driver.get(config.ADMIN_URL)
        page = BasePage(driver)
    with allure.step('Открытие меню кликом на иконку пользователя'):
        icon_user = page.element_clickable(AdminDevPageUserMenuLocators.USER_MENU_ICON)
        icon_user.click()
        user_menu = UserMenu(driver)
    soft = SoftAsserts()
    user_menu.soft_check_common_elements_on_user_menu(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск элементов в табе "Опубликовано"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_published(driver, config):
    with allure.step('Открытие таба "Опубликовано" в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        open_draft_tab(driver, config, mock='2171162010,1371542786', tab='#application-info-published')
        published_draft = AppPagePublishDraft(driver)
    soft = SoftAsserts()
    published_draft.select_russian_language()
    published_draft.soft_check_elements_on_draft_published_tab(soft_assert=soft)
    soft.assert_true(
        published_draft.get_game_translated_value_text() != '',
        'Нашли на странице пустой текст в кнопке о переводе игры',
    )
    with allure.step('Проверка, что тексты в опубликованном черновике не пустые'):
        soft.assert_true(published_draft.get_name_value_text() != '', 'Нашли на странице пустой текст в названии игры')
        soft.assert_true(published_draft.get_seo_value_text() != '', 'Нашли на странице пустой текст в поле SEO')
        soft.assert_true(
            published_draft.get_about_game_value_text() != '', 'Нашли на странице пустой текст в информации об игре'
        )
        soft.assert_true(
            published_draft.get_how_to_play_value_text() != '', 'Нашли на странице пустой текст в инструкции Как играть'
        )
        soft.assert_true(
            published_draft.get_version_value_text() != '',
            'Нашли на странице пустой текст в поле со значением версии игры',
        )
        soft.assert_true(
            published_draft.get_category_value_text() != '', 'Нашли на странице пустой текст в значении поля категорий'
        )
        soft.assert_true(
            published_draft.get_tags_value_text() != '', 'Нашли на странице пустой текст в значении поля тегов'
        )
        soft.assert_true(
            published_draft.get_keywords_value_text() != '', 'Нашли на странице пустой текст в значении ключевых слов'
        )
        soft.assert_true(
            published_draft.get_age_value_text() != '', 'Нашли на странице пустой текст в значении возраста'
        )
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск элементов в табе "Панель управления"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_application_panel(driver, config):
    with allure.step('Открытие таба "Панель управления" в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_AB_EXP_DEV)
        draft_page = AppPageApplicationPanelTab(driver)
    soft = SoftAsserts()
    draft_page.soft_check_common_elements_on_tab_application_panel(soft_assert=soft)
    soft.assert_all()
    with allure.step('Проверка, что при наведении на тултип - всплывает попап с подсказкой'):
        find_hint = draft_page.get_visible_element(AdminDraftPageApplicationPanelLocators.HINT)
        draft_page.hover_element(find_hint)
        draft_page.get_visible_element(AdminDraftPageApplicationPanelLocators.HINT_CONTENT)
    with allure.step('Проверка отображения тултипа в панели управления'):
        draft_page.get_visible_element(AdminDraftPageApplicationPanelLocators.HINTS)
    with allure.step(
        'Клик по кнопке "Как подключить" в алерте и сравнение ссылки открывшейся в новом окне с ожидаемой'
    ):
        draft_page.get_visible_element(AdminDraftPageApplicationPanelLocators.APPLICATION_ALERTS_BUTTON).click()
        draft_page.switch_to_window(1)
        opened_url = driver.current_url
        assert (
            opened_url == 'https://yandex.ru/dev/games/doc/ru/console/purchases'
        ), f'Ссылка {opened_url} в урле не совпадает с ожидаемой'
        draft_page.switch_to_window(0)
    with allure.step('Клик по виджету и сравнение ссылки открывшейся в этом же окне с ожидаемой'):
        draft_page.get_visible_element(AdminDraftPageApplicationPanelLocators.WIDGET).click()
        opened_url = driver.current_url
        assert '#metrics' in opened_url, f'Ссылка {opened_url} в урле не совпадает с ожидаемой'
    with allure.step('Проверка, что по клику загрузилась страница с метриками'):
        draft_page.get_present_element(AdminMetricsLocators.METRICS_PAGE, timeout=10.0)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Загрузка архива игры в черновик')
@allure.severity(severity_level='NORMAL')
def test_upload_archive(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        base_page = BasePage(driver)
        click_random_draft(base_page)
        draft_page = EditingDraftMethods(driver)
    with allure.step('Загрузка архива игры'):
        button_archive_attach_control = draft_page.get_upload_archive_button_element()
        draft_page.scroll_to_web_element(button_archive_attach_control)
        draft_page.click_through(button_archive_attach_control)
        path_to_archive = './data/admin_draft_files/archive.zip'
        upload_file(button_archive_attach_control, path_to_archive)
        draft_page.element_invisible(AdminDraftPageUploadFiles.THROBBER)
    with allure.step('Сохранение изменений'):
        draft_page.save_button_click()
    with allure.step('Надпись "Файл загружен" пропала'):
        draft_page.element_invisible(AdminDraftPageUploadFiles.LOAD_INDICATOR)
    with allure.step('Проверка видимости кнопки "Скачать архив" после сохранения изменений'):
        draft_page.get_visible_element(AdminDraftPageUploadFiles.BUTTON_DOWNLOAD_ARCHIVE)
    draft_page.wait_for_checked_status(max_wait_time=120)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка выпадающего списка у тегов в черновике')
@allure.severity(severity_level='NORMAL')
def test_check_available_tags(driver, config):
    with allure.step('Открытие нового черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = MainPage(driver)
        create_app(page)
        draft_page = EditingDraftMethods(driver)
    draft_page.check_tags()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка тумблеров в черновике')
@allure.severity(severity_level='NORMAL')
def test_check_available_switches(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        base_page = BasePage(driver)
        click_random_draft(base_page)
        draft_page = EditingDraftMethods(driver)
    draft_page.check_switches()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Загрузка мобильных и десктопных скриншотов в черновик')
@allure.severity(severity_level='NORMAL')
def test_upload_screenshots(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = CommonAdminApplicationsPage(driver)
        draft_page = create_app(page)
    with allure.step('Загружаем мобильные скриншоты и проверяем, что они загрузились'):
        draft_page.upload_screenshots(platform='mobile')
        draft_page.save_button_click()
        check_uploaded_materials(draft_page, image_type='screenshots', expected_num_of_images=2)
    with allure.step('Выбираем в селекторе Десктопные'):
        screenshots_selector = draft_page.element_clickable(AdminDraftPageUploadFiles.INSTRUCTIONS_SELECT)
        draft_page.scroll_to_click(screenshots_selector)
        draft_page.element_clickable(AdminDraftPageUploadFiles.INSTRUCTIONS_SELECT_DESKTOP).click()
    with allure.step('Загружаем десктопные скриншоты и проверяем, что они загрузились'):
        draft_page.upload_screenshots(platform='desktop')
        draft_page.save_button_click()
        check_uploaded_materials(draft_page, image_type='screenshots', expected_num_of_images=2)
    with allure.step('Проверяем появление крестика у скриншотов'):
        draft_page.get_present_element(AdminDraftPageUploadFiles.CROSS_BUTTON)
    with allure.step('Проверяем появление кнопки "Изменить порядок"'):
        draft_page.get_present_element(AdminDraftPageUploadFiles.REORDER_BUTTON, timeout=10.0)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Загрузка иконки и обложки в черновик')
@allure.severity(severity_level='NORMAL')
def test_upload_icon_and_cover(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = MainPage(driver)
        draft_page = create_app(page)
    draft_page.upload_icon_cover_gif_materials(picture_type='icon')
    draft_page.upload_icon_cover_gif_materials(picture_type='cover')
    check_uploaded_materials(draft_page, image_type='cover_and_icon', expected_num_of_images=2)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Загрузка и удаление гифки в черновике')
@allure.severity(severity_level='NORMAL')
def test_upload_gif(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = MainPage(driver)
        draft_page = create_app(page)
    draft_page.upload_icon_cover_gif_materials(picture_type='gif')
    check_uploaded_materials(draft_page, image_type='cover_and_icon', expected_num_of_images=1)
    draft_page.cross_button_click()
    draft_page.save_button_click()
    with allure.step('Проверка, что гифки нет'):
        draft_page.element_invisible(AdminDraftPageUploadFiles.ATTACH_ICON_AND_COVER)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Загрузка и удаление видео в черновике')
@allure.severity(severity_level='NORMAL')
def test_upload_video(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = MainPage(driver)
        draft_page = create_app(page)
    draft_page.upload_and_check_video_materials(video_type='promo-video')
    draft_page.upload_and_check_video_materials(video_type='video_ad')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Заполнение обязательных полей в черновике - название, seo, как играть, об игре')
@allure.severity(severity_level='NORMAL')
def test_fill_required_fields(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        base_page = BasePage(driver)
        click_random_draft(base_page)
        draft_page = EditingDraftMethods(driver)
    with allure.step('Ввод текста в текстовые поля с валидацией - Как играть, Описание для SEO, Об игре'):
        blocks_with_validation = [
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD
            ),
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD
            ),
            draft_page.get_visible_element(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD
            ),
        ]
        for block in blocks_with_validation:
            if block.text != '':
                clear_textarea(draft_page, block)
            valid_string = get_random_string_with_letters(length=100)
            block.send_keys(valid_string)
    draft_page.save_button_click()
    with allure.step('Ввод текста в поле "Название"'):
        name = draft_page.get_visible_element(AdminDraftPageUploadFiles.INPUT_NAME)
        name_value = name.get_attribute('value')
        if name_value == '':
            input_text = 'Используется для автотестов. НЕ УДАЛЯТЬ!'
            name.send_keys(input_text)
        else:
            clear_input(name)
            input_text = 'Используется для автотестов. НЕ УДАЛЯТЬ!'
            name.send_keys(input_text)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Отправка на модерацию и публикация черновика популярной игры')
@allure.severity(severity_level='NORMAL')
def test_publish_draft(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        driver.get(config.ADMIN_URL_DRAFT_FOR_PUBLICATION)
        draft_page = BasePage(driver)
        check_draft_availability_for_delete(draft_page)
        check_draft_availability(draft_page)
        helper = AdminAutotestsAPIHelper(config)
        with allure.step('Отправить на модерацию'):
            helper.change_moderation_status_for_draft(DraftStatus.CHECKING, moderation_step='Отправить на модерацию')
        with allure.step('Пропустить проверки'):
            helper.change_moderation_status_for_draft(DraftStatus.PREPARED, moderation_step='Пропустить проверки')
        with allure.step('Принять'):
            helper.change_moderation_status_for_draft(DraftStatus.CHECKED, moderation_step='Принять на модерацию')
        driver.refresh()
        with allure.step('Клик по кнопке "Опубликовать"'):
            draft_page.element_clickable(AdminDraftPagePublishedDraftLocators.PUBLISH_BUTTON, timeout=10).click()
        with allure.step('Черновик опубликован, на странице отображается кнопка "Создать черновик"'):
            draft_page.get_visible_element(AdminDraftPagePublishedDraftLocators.CREATE_DRAFT_BUTTON, timeout=10.0)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Удаление черновика')
@allure.severity(severity_level='NORMAL')
def test_delete_draft(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        draft_page = BasePage(driver)
        click_random_draft(draft_page)
        check_draft_availability(draft_page)
    check_draft_availability_for_delete(draft_page)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Создание, редактирование, приостановление промокампании в админке')
@allure.severity(severity_level='NORMAL')
def test_promo_campaign_in_admin(driver, config, stop_active_promo_campaign):
    with allure.step('Открытие черновика с промокампанией'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_PROMO_ADS)
        add_data = AdminDirectHelper(config)
        add_data.add_data_for_draft_with_promo_campaign(driver)
        driver.refresh()
        draft_page = BasePage(driver)
    with allure.step('Проверка наличия активной промокампании'):
        find_create_button = driver.find_elements(*AdminDraftPagePromoCampaignLocators.DISABLE_CREATE_BUTTON)
    with allure.step('Создание промокампании'):
        if find_create_button:
            max_wait_time = 60
            page_promo = EditingNewPromoCampaign(driver)
            soft = SoftAsserts()
            page_promo.soft_check_common_elements_on_editing_new_promo_compaign_page(soft_assert=soft)
            soft.assert_all()
            add_text_for_input_in_draft_with_promo(page_promo)
            draft_page.scroll_to_bottom()
            create_button = draft_page.element_clickable(AdminDraftPagePromoCampaignLocators.CREATE_BUTTON)
            draft_page.click_through(create_button)
        else:
            max_wait_time = 20
            with allure.step('Редактирование запущенной ранее промокампании'):
                change_button = draft_page.element_clickable(
                    AdminDraftPagePromoCampaignLocators.CHANGE_BUTTON, timeout=10.0
                )
                draft_page.scroll_to_click(change_button)
                page_promo = EditingCreatedPromoCampaign(driver)
                soft = SoftAsserts()
                page_promo.soft_check_common_elements_on_editing_created_promo_compaign_page(soft_assert=soft)
                soft.assert_all()
                add_text_for_input_in_draft_with_promo(page_promo)
            with allure.step('Сохранение данных'):
                save_button = draft_page.element_clickable(AdminDraftPagePromoCampaignLocators.SAVE_BUTTON)
                draft_page.click_through(save_button)
            with allure.step('Клик на кнопку "Запустить"'):
                launch_button = draft_page.element_clickable(AdminDraftPagePromoCampaignLocators.LAUNCH_BUTTON)
                draft_page.click_through(launch_button)
    page_promo.wait_for_checked_status_campaign(max_wait_time=max_wait_time)
    stop_promo_campaign(page_promo)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка графика и фильтров по устройствам в табе "Продвижение"')
@allure.severity(severity_level='NORMAL')
def test_charts_for_promo_campaign_in_admin(driver, config, stop_active_promo_campaign):
    with allure.step('Открытие черновика с промокампанией'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_PROMO_ADS)
        add_data = AdminDirectHelper(config)
    add_data.add_data_for_draft_with_promo_campaign(driver)
    driver.refresh()
    page = EditingCreatedPromoCampaign(driver)
    page.check_charts()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка публикаци конфига в табе "Флаги"')
@allure.severity(severity_level='NORMAL')
def test_publish_config_in_tab_flags(driver, config):
    input_text = get_random_string_with_letters(length=10)
    with allure.step('Открытие таба "Флаги" в черновике'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        base_page = BasePage(driver)
        disable_draft_filtering(base_page)
        click_random_draft(base_page)
        base_page.element_clickable(AdminFlagsTabLocators.FLAGS_TAB).click()
        page = AppPageFrame(driver)
        page.switch_to_frame(AdminDraftPageFrameLocators.FRAME)
    page.create_project_for_flags_and_experiments()
    with allure.step('Переход в попап редактирования флагов'):
        page.element_clickable(AdminFlagsTabLocators.CREATE_BUTTON).click()
    with allure.step('Ввод текста в поля "Название" и "Значение"'):
        page.element_clickable(AdminFlagsTabLocators.INPUT_NAME).send_keys(input_text)
        page.element_clickable(AdminFlagsTabLocators.INPUT_VALUE).send_keys(input_text)
        page.element_clickable(AdminFlagsTabLocators.SAVE_BUTTON).click()
    with allure.step('Публикация конфига'):
        page.element_clickable(AdminFlagsTabLocators.CONFIG_PUBLISH_BUTTON).click()
        page.element_clickable(AdminFlagsTabLocators.PUBLISH_BUTTON).click()
    with allure.step('Проверка, что флаг добавлен в таблицу'):
        result = page.get_visible_element(AdminFlagsTabLocators.RESULT, timeout=10.0).text
        assert result == input_text, f'Флаг {input_text} не добавился в таблицу!'
    page.remove_flag()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка запуска эксперимента в табе "Эксперименты"')
@allure.severity(severity_level='NORMAL')
def test_launch_experiment_in_tab_experiments(driver, config):
    input_text = get_random_string_with_letters(length=10)
    with allure.step('Открытие таба "Эксперименты" в черновике'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        page = MainPage(driver)
        draft_page = create_app(page)
        draft_page.element_clickable(AdminExperimentsTabLocators.EXPERIMENTS_TAB).click()
        draft_page = AppPageFrame(driver)
        draft_page.switch_to_frame(AdminDraftPageFrameLocators.FRAME)
        draft_page.create_project_for_flags_and_experiments()
    with allure.step('Переход на страницу редактирования экспериментов'):
        draft_page.element_clickable(AdminExperimentsTabLocators.CREATE_EXP_BUTTON).click()
        experiment_creation_page = AppPageExperimentCreationPage(driver)
        soft = SoftAsserts()
        experiment_creation_page.soft_check_common_elements_on_tab_experiments(soft_assert=soft)
        soft.assert_all()
    with allure.step('Ввод текста в поля "Название", "Key", "Value"'):
        experiment_creation_page.get_input_title_element().send_keys(input_text)
        experiment_creation_page.get_input_key_element().send_keys(input_text)
        experiment_creation_page.get_input_value_element().send_keys(input_text)
    with allure.step('Запуск эксперимента'):
        experiment_creation_page.click_save_button()
        draft_page.element_clickable(AdminExperimentsTabLocators.LAUNCH_BUTTON).click()
        experiment_creation_page.get_visible_elements(AdminExperimentsTabLocators.EXPERIMENT)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск элементов в табе "Перевод игры"')
@allure.severity(severity_level='NORMAL')
def test_find_elements_in_tab_game_translation(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        driver.get(config.ADMIN_URL_DRAFT_FOR_TRANSLATION)
    with allure.step('Инициализация поиска элементов в табе "Перевод игры"'):
        BasePage(driver).get_visible_element(AdminDraftPageGameTranslationLocators.GAME_TRANSLATION_CONTENT)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка списка доступных платформ в черновике для разработчика')
@allure.severity(severity_level='NORMAL')
def test_check_available_platforms_for_dev(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        draft_page = BasePage(driver)
        click_random_draft(draft_page)
    with allure.step('Выбор всех платформ в списке'):
        select_platforms_button = draft_page.element_clickable(AdminDraftPagePlatformsForDevLocators.PLATFORM_BUTTON)
        draft_page.scroll_to_click(select_platforms_button)
        draft_page.element_clickable(AdminDraftPagePlatformsForDevLocators.PLATFORM_ALL_BUTTON).click()
        platforms_for_dev = DraftPage(driver)
    soft = SoftAsserts()
    platforms_for_dev.soft_check_elements_on_platform_for_dev_list(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Отправка на модерацию черновика A/B эксперимента разработчиком "Тест на всю аудиторию"')
@allure.severity(severity_level='NORMAL')
def test_ab_experiment_launch_dev_whole_audience(driver, config):
    with allure.step('Открытие черновика для запуска эксперимента разработчиком'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_AB_EXP_DEV)
        draft_page = BasePage(driver)
        click_draft_tab(draft_page)
        check_draft_availability_for_delete(draft_page)
        click_ab_tab(draft_page)
        accept_offer_for_eu(draft_page)
    cancel_experiment_moderation(draft_page)
    soft = SoftAsserts()
    ab_exp_home_page = AppPageABTestIcons(driver)
    ab_exp_home_page.soft_check_elements_on_ab_tests_home_page(soft_assert=soft)
    soft.assert_all()
    ab_exp_home_page.check_widgets_count()
    with allure.step(
        'Переход с лендинг-страницы запуска A/B экспериментов на страницу редактирования заявки на эксперимент "Тест на всю аудиторию"'
    ):
        ab_exp_home_page.find_element_and_click(AdminDraftPageABExperimentLaunch.ABT_BUTTON)
    with allure.step('Отправка на модерацию заявки на AB-эксперимент и отмена заявки'):
        ab_exp_page = EditingABExperimentsPage(driver)
        ab_exp_page.soft_check_elements_on_ab_tests_editing_page(soft_assert=soft)
        soft.assert_all()
        launch_ab_experiment(config, ab_exp_page, role='dev')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Модерация черновика A/B эксперимента админом "Тест на всю аудиторию"')
@allure.severity(severity_level='NORMAL')
def test_ab_experiment_launch_admin_whole_audience(driver, config, remove_active_ab_exp):
    with allure.step('Открытие черновика для запуска эксперимента админом'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        driver.get(config.ADMIN_URL_DRAFT_FOR_AB_EXP_ADMIN)
        draft_page = BasePage(driver)
        click_draft_tab(draft_page)
        check_draft_availability_for_delete(draft_page)
        click_ab_tab(draft_page)
        accept_offer_for_eu(draft_page)
    soft = SoftAsserts()
    ab_exp_home_page = AppPageABTestIcons(driver)
    ab_exp_home_page.soft_check_elements_on_ab_tests_home_page(soft_assert=soft)
    soft.assert_all()
    ab_exp_home_page.check_widgets_count()
    with allure.step(
        'Переход с лендинг-страницы запуска A/B экспериментов на страницу редактирования заявки на эксперимент "Тест на всю аудиторию"'
    ):
        ab_exp_home_page.element_clickable(AdminDraftPageABExperimentLaunch.ABT_BUTTON).click()
    with allure.step('Отправка на модерацию заявки на AB-эксперимент и отмена заявки'):
        ab_exp_page = EditingABExperimentsPage(driver)
        ab_exp_page.soft_check_elements_on_ab_tests_editing_page(soft_assert=soft)
        soft.assert_all()
        launch_ab_experiment(config, ab_exp_page, role='admin')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск игры в админке в аккаунте разработчика')
@allure.severity(severity_level='NORMAL')
def test_search_app_for_dev(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        app_page = MainPage(driver)
    search_app(app_page)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Поиск игры в админке в аккаунте админа')
@allure.severity(severity_level='NORMAL')
def test_search_app_for_admin(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        app_page = MainPage(driver)
    search_app(app_page)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка фильтрации игры по статусу приложения в учетке админа')
@allure.severity(severity_level='NORMAL')
def test_filtration_apps_for_admin(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        app_page = MainPage(driver)
    filtration_apps(app_page, role='admin')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка фильтрации игры по статусу черновика в учетке разработчика')
@allure.severity(severity_level='NORMAL')
def test_filtration_apps_for_dev(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        app_page = MainPage(driver)
    filtration_apps(app_page, role='dev')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка пагинации в аккаунте разработчика')
@allure.severity(severity_level='NORMAL')
def test_pagination_for_dev(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        driver.get(config.ADMIN_URL)
        page = CommonAdminApplicationsPage(driver)
        disable_draft_filtering(page)
    page.check_pagination()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка пагинации в аккаунте админа')
@allure.severity(severity_level='NORMAL')
def test_pagination_for_admin(driver, config):
    with allure.step('Открытие админки'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config)
        driver.get(config.ADMIN_URL)
    with allure.step('Инициализация страницы с приложениями'):
        page = CommonAdminApplicationsPage(driver)
    page.check_pagination()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка оферты на странице с приложениями и в профиле разработчика')
@allure.severity(severity_level='NORMAL')
def test_check_accept_offer_for_eu(driver, config):
    with allure.step('Открытие страницы профиля в админке'):
        driver.get(config.ADMIN_URL)
        login_dev_with_draft(driver, config)
        driver.get(config.ADMIN_URL)
        page = MainPage(driver)
        page.click_profile_button()
    profile_page = ProfilePage(driver)
    check_accept_eu_offer_for_profile_and_applications_pages(profile_page)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения и работы компонентов таба "Метрики" в админке')
@allure.severity(severity_level='NORMAL')
def test_check_tab_metrics(driver, config):
    with allure.step('Открытие таба "Метрики" в черновике'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_APPLICATION_DRAFT_PAGE_METRICS_TAB)
        metrics_tab = AppPageMetricsTab(driver)
    soft = SoftAsserts()
    metrics_tab.soft_check_common_elements_on_tab_metrics(soft_assert=soft)
    soft.assert_all()
    metrics_tab.check_chartkits_for_metrics_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения и работы компонентов таба "Промоакции" в админке')
@allure.severity(severity_level='NORMAL')
def test_check_tab_promotions(driver, config):
    with allure.step('Открытие таба "Промоакции" в черновике'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_APPLICATION_DRAFT_PAGE_PROMOTIONS_TAB)
        promotions_tab = AppPagePromotionsTab(driver)
    with allure.step('При наличии активной промоакции — удаляем её'):
        active_promotions = promotions_tab.driver.find_elements(
            *AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_ROW
        )
        if active_promotions:
            promotions_tab.delete_promotion()
    soft = SoftAsserts()
    promotions_tab.soft_check_common_elements_on_tab_promotions(soft_assert=soft)
    soft.assert_all()
    promotions_tab.create_promotion()
    promotions_tab.change_time()
    promotions_tab.submit_promotion()
    promotions_tab.delete_promotion()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Владелец приложения"')
@allure.severity(severity_level='NORMAL')
def test_scopes_owner_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_OWNER)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_owner_role(soft_assert=soft)
    soft.assert_all()
    page.check_application_panel_tab()
    page.check_leaderboards_tab()
    page.check_settings_tab()
    page.check_ai_tab()
    page.check_metrics_inap_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Разработчик"')
@allure.severity(severity_level='NORMAL')
def test_scopes_developer_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_DEVELOPER)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_developer_role(soft_assert=soft)
    soft.assert_all()
    page.check_published_tab()
    page.check_ads_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Администратор"')
@allure.severity(severity_level='NORMAL')
def test_scopes_admin_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_ADMIN)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_admin_role(soft_assert=soft)
    soft.assert_all()
    page.check_metrics_tab()
    page.check_purchases_tab()
    page.check_distribution_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Менеджер рекламы"')
@allure.severity(severity_level='NORMAL')
def test_scopes_manager_ads_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_MANAGER_ADS)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_manager_ads_role(soft_assert=soft)
    soft.assert_all()
    page.check_draft_tab()
    page.check_direct_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Менеджер приложений"')
@allure.severity(severity_level='NORMAL')
def test_scopes_manager_apps_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_MANAGER_APPS)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_manager_apps_role(soft_assert=soft)
    soft.assert_all()
    page.check_ab_tab()
    page.check_promotions_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Поддержка"')
@allure.severity(severity_level='NORMAL')
def test_scopes_manager_support_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_SUPPORT)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
        soft = SoftAsserts()
        page = ScopesPage(driver)
    page.soft_check_visible_tabs_for_support_role(soft_assert=soft)
    soft.assert_all()
    page.check_reviews_tab()
    page.check_flags_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка скоупов для роли "Просмотр дохода"')
@allure.severity(severity_level='NORMAL')
def test_scopes_manager_revenue_role(driver, config):
    with allure.step('Открытие черновика в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_SCOPE_REVENUE)
        url = (
            config.ADMIN_URL_DRAFT_FOR_SCOPES_PRESTABLE
            if config.ENV == 'prestable'
            else config.ADMIN_URL_DRAFT_FOR_SCOPES_TESTINGS
        )
        driver.get(url)
    with allure.step('Проверка, что на странице отображается ошибка "Доступ запрещен"'):
        base_page = BasePage(driver)
        base_page.get_visible_element(AdminScopesLocators.ACCESS_ERROR)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка редиректа на страницу черновика в каталоге с ?debug-mode в урле')
@allure.severity(severity_level='NORMAL')
def test_check_redirect_to_draft_with_debug_param(driver, config):
    with allure.step('Открытие черновика игры 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_CHECK_REDIRECT_TO_DRAFT)
        page = BasePage(driver)
        check_draft_availability(page)
        draft_page = DraftPage(driver)
    with allure.step(
        'Проверка, что по кнопке "Открыть черновик с debug-панелью" открывается вкладка черновика игры с ?debug-mode в ссылке'
    ):
        draft_page.check_redirect_to_draft(draft_url_with_debug=True)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка редиректа на страницу черновика в каталоге')
@allure.severity(severity_level='NORMAL')
def test_check_redirect_to_draft_without_debug_param(driver, config):
    with allure.step('Открытие черновика игры 1212!'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_CHECK_REDIRECT_TO_DRAFT)
        page = BasePage(driver)
        check_draft_availability(page)
        draft_page = DraftPage(driver)
    with allure.step('Проверка, что по кнопке "Открыть черновик" открывается вкладка черновика игры'):
        draft_page.check_redirect_to_draft()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Отправка на модерацию заявки на эксперимент в табе AB-тесты версий')
@allure.severity(severity_level='NORMAL')
def test_ab_builds_experiment_launch_dev(driver, config):
    skip_test_by_env(config, 'games-test', reason='GAMES-36781')
    with allure.step('Открытие черновика для отправки на модерацию эксперимента разработчиком'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_DRAFT_FOR_AB_EXP_DEV)
        draft_page = BasePage(driver)
        click_build_exp_tab(draft_page)
    remove_active_request_for_ab_build(draft_page)
    build_exp_main_page = AppPageBuildsExp(driver)
    soft = SoftAsserts()
    build_exp_main_page.soft_check_elements_on_builds_tests_main_page(soft_assert=soft)
    with allure.step(
        'Переход с лендинг-страницы запуска A/B-тестов версий на страницу редактирования заявки на эксперимент'
    ):
        build_exp_main_page.find_element_and_click(AdminDraftPageABExperimentLaunch.ABT_BUTTON)
        build_exp_launch_page = AppPageEditingBuildExperiments(driver)
        build_exp_launch_page.soft_check_elements_on_build_exp_editing_page(soft_assert=soft)
        soft.assert_all()
    build_exp_launch_page.send_text_to_fields()
    build_exp_launch_page.submit_build_ab_experiment_request()
    build_exp_launch_page.wait_for_checked_status_for_ab_builds()
    build_exp_launch_page.submit_request_for_ab_builds()
    build_exp_launch_page.cancel_and_delete_request_for_ab_builds()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения таба "Юридический профиль на новой странице профиля"')
@allure.severity(severity_level='NORMAL')
def test_new_profile_legal_tab_view(driver, config):
    with allure.step('Открытие страницы нового профиля в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_ACCOUNT)
        driver.get(config.ADMIN_URL_WITH_NEW_PROFILE_FLAG)
        new_profile_page = NewProfilePage(driver)
    new_profile_page.open_legal_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения таба "Реквизиты" на новой странице профиля')
@allure.severity(severity_level='NORMAL')
def test_new_profile_details_tab_view(driver, config):
    with allure.step('Открытие страницы нового профиля в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_ACCOUNT)
        driver.get(config.ADMIN_URL_WITH_NEW_PROFILE_FLAG)
        new_profile_page = NewProfilePage(driver)
    new_profile_page.open_details_tab()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка отображения таба "Документы" на новой странице профиля')
@allure.severity(severity_level='NORMAL')
def test_new_profile_documents_tab_view(driver, config):
    with allure.step('Открытие страницы нового профиля в админке'):
        driver.get(config.ADMIN_URL)
        login_admin_with_draft(driver, config, account=ADMIN_PROMO_ADS)
        driver.get(config.ADMIN_URL_WITH_NEW_PROFILE_FLAG)
        new_profile_page = NewProfilePage(driver)
    new_profile_page.open_documents_tab()
    documents_tab = NewProfileDocumentsTab(driver)
    soft = SoftAsserts()
    documents_tab.soft_check_elements_in_documents_tab_for_new_profile_page(soft_assert=soft)
    soft.assert_all()
