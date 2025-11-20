import random
import allure

from data.accounts.admin_account_data import ADMIN_OLD_DEV, ADMIN_ACCOUNT
from locators.admin_dev_page_locators import (
    AdminDraftPagePublishedDraftLocators,
    AdminDevPageApplicationsDraftLocators,
    AdminDraftPagePromoCampaignLocators,
    AdminDevPageLocators,
    AdminDraftPageModalWindowLocators,
    AdminDraftPageABExperimentLaunch,
    AdminEuroOfferLocators,
    AdminApplicationsPageLocators,
    AdminDraftPageUploadFiles,
    AdminDevPageProfileLocators,
    AdminDraftPageBuildExpLaunch,
)
from pages.admin.draft_page import EditingDraftMethods
from pages.base_pages import BasePage
from utilities.common.utils import clear_textarea, clear_input, upload_file
from utilities.login.login_user import login_user


def define_timeout(config):
    timeout = 10 if config.ENV == 'prestable' else 7
    return float(timeout)


def get_draft_url(driver, config, _hash='#application-info-draft', mock=None):
    param = f'?usemock={mock}' if mock else ''
    try:
        return f"{config.ADMIN_URL}application/{driver.admin_tests_data['data'][-1]['id']}{param}{_hash}"
    except KeyError:
        raise Exception('Список data данных для url черновика отсутствует')


@allure.step('Открытие страницы черновика')
def open_draft_tab(driver, config, tab='', mock=''):
    driver.get(config.ADMIN_URL)
    login_dev_with_draft(driver, config)
    driver.get(get_draft_url(driver, config, _hash=tab, mock=mock))
    return BasePage(driver)


@allure.step('При отсутствии в игре черновика - создается черновик')
def check_draft_availability(page):
    find_create_draft_button = page.driver.find_elements(*AdminDraftPagePublishedDraftLocators.CREATE_DRAFT_BUTTON)
    if find_create_draft_button:
        page.click_through(find_create_draft_button[0])
    page.get_visible_element(
        AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE_APPLICATION_INFO_TITLE
    )


@allure.step('Авторизация разработчиком с черновиками')
def login_dev_with_draft(driver, config, lang='ru', full=False):
    login_user(driver, lang=lang, full=full, yandex_account=ADMIN_OLD_DEV)
    reopen_admin_page(driver, config)


@allure.step('Авторизация администратором с черновиками')
def login_admin_with_draft(driver, config, lang='ru', full=False, account=ADMIN_ACCOUNT):
    login_user(driver, lang=lang, full=full, yandex_account=account)
    reopen_admin_page(driver, config)


@allure.step('Переоткрыть страницу админки')
def reopen_admin_page(driver, config):
    """Метод для повторного открытия страницы админки, GAMESAUTOMATION-390.
    Необходим в случае не срабатывания редиректа в админку со страницы паспорта."""

    get_current_url = driver.current_url
    if get_current_url != config.ADMIN_URL:
        driver.get(config.ADMIN_URL)


@allure.step('Ввод суммы в поле ввода на странице запуска кампании')
def add_text_for_input_in_draft_with_promo(page):
    find_input = page.get_visible_element(AdminDraftPagePromoCampaignLocators.INPUT)
    input_text = '5555'
    page.click_through_action(find_input)
    clear_input(find_input)
    find_input.send_keys(input_text)
    page.element_invisible(AdminDraftPagePromoCampaignLocators.ERROR)


@allure.step('Приостановление промокампании и проверка статуса "Остановлена"')
def stop_promo_campaign(page):
    stop_button = page.get_visible_element(AdminDraftPagePromoCampaignLocators.STOP_BUTTON, timeout=15.0)
    page.click_through_action(stop_button)
    page.get_visible_element(AdminDraftPagePromoCampaignLocators.DIRECT_CAMPAIGN_STATUS_STOPPED, timeout=15.0)
    found_button = page.driver.find_elements(*AdminDraftPagePromoCampaignLocators.LAUNCH_BUTTON)
    assert (
        found_button
    ), 'Возможно, промокампания не была остановлена. Нужно проверить статус промокампании руками в админке'


@allure.step('Клик на случайный черновик из списка')
def click_random_draft(page):
    drafts = page.get_present_elements(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW)
    page.scroll_to_click(random.choice(drafts))
    check_draft_availability(page)


@allure.step('При наличии описаний в черновике - очистка полей')
def clear_draft_inputs(page):
    blocks_with_validation = [
        page.get_visible_element(
            AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD
        ),
        page.get_visible_element(AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD),
        page.get_visible_element(AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD),
    ]

    for block in blocks_with_validation:
        clear_textarea(page, block)


@allure.step('Удаление черновика при его наличии')
def check_draft_availability_for_delete(page):
    """При наличии в игре черновика - черновик удаляется"""

    with allure.step('Поиск кнопки три точки (за ней кнопка Удалить) в панеле управления на странице черновика'):
        more_button = page.driver.find_elements(
            *AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTON_MORE
        )
    with allure.step('Если в черновике есть три точки (за ней кнопка Удалить), то черновик удаляется'):
        if more_button:
            page.element_clickable(more_button[0]).click()
            page.element_clickable(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTONS_DELETE
            ).click()
            page.element_clickable(AdminDraftPageModalWindowLocators.BUTTON_OK).click()
            page.get_visible_element(AdminDraftPagePublishedDraftLocators.CREATE_DRAFT_BUTTON)


@allure.step('Клик в таб Черновик')
def click_draft_tab(page):
    page.element_clickable(AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_DRAFT).click()


@allure.step('Клик в таб A/B-тесты версий')
def click_build_exp_tab(page):
    build_exp_tab = page.element_clickable(AdminDraftPageBuildExpLaunch.BUILD_EXP_TAB)
    page.click_through_action(build_exp_tab)


@allure.step('Клик в таб A/B-тест иконок')
def click_ab_tab(page):
    ab_tab = page.element_clickable(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB)
    page.click_through_action(ab_tab)


@allure.step('Если эксперимент на модерации - отзываем эксперимент с модерации')
def cancel_experiment_moderation(page):
    find_button_cancel_moderation = page.driver.find_elements(
        *AdminDraftPageABExperimentLaunch.CANCEL_MODERATION_BUTTON
    )
    if find_button_cancel_moderation:
        page.click_through(find_button_cancel_moderation[0])
        found_page = page.driver.find_elements(*AdminDraftPageABExperimentLaunch.ABT_WIDGETS)
        assert (
            found_page
        ), 'Ожидали переход на главную страницу AB-тестирования. Нужно отменить заявку руками в черновике эксперимента по ссылке и перезапустить тесты или перепройти кейс руками'


@allure.step('Принятие оферты разработчика для EU')
def accept_offer_for_eu(page):
    """Метод для принятия EU оферты разработчиком"""

    find_button = page.driver.find_elements(*AdminEuroOfferLocators.OFFER_BUTTON_ACCEPT)
    if find_button:
        find_checkbox = page.get_present_element(AdminEuroOfferLocators.CHECKBOX)
        page.click_through(find_checkbox)
        page.click_through(find_button[0])
        page.element_invisible(AdminEuroOfferLocators.OFFER_ALERT, timeout=10.0)


@allure.step('Проверка EU оферты в профиле разработчика и на странице с приложениями')
def check_accept_eu_offer_for_profile_and_applications_pages(page):
    """Метод для проверки EU оферты разработчиком на странице с приложениями и в профиле"""

    with allure.step('Если оферта в профиле не принята - принимаем оферту'):
        button = page.driver.find_elements(*AdminEuroOfferLocators.OFFER_BUTTON_ACCEPT)
        if button:
            page.scroll_to_bottom()
            page.get_present_element(AdminDevPageProfileLocators.OFFER_CHECKBOX, timeout=10.0).click()
            button[0].click()
    with allure.step('Отказываемся от ранее принятой в профиле оферты'):
        page.scroll_to_bottom()
        page.element_clickable(AdminDevPageProfileLocators.OFFER_DECLINE_BUTTON, timeout=10.0).click()
        page.element_clickable(AdminDevPageProfileLocators.OFFER_ALERT_BUTTON, timeout=10.0).click()
    with allure.step('Переходим на главную страницу с приложениями'):
        button = page.get_present_element(AdminDevPageLocators.DEV_ACCOUNT_PAGE_APP_BUTTON)
        page.click_through(button)
    with allure.step('Принимаем оферту на странице с приложениями'):
        page.get_present_element(AdminEuroOfferLocators.CHECKBOX).click()
        page.element_clickable(AdminEuroOfferLocators.OFFER_BUTTON_ACCEPT).click()
        page.element_invisible(AdminEuroOfferLocators.OFFER_ALERT, timeout=10.0)


@allure.step('Поиск игры {game_title} в админке')
def search_app(page, game_title='1212!'):
    """Метод проверки поиска игры в админке"""

    find_input = page.element_clickable(AdminDevPageLocators.DEV_ACCOUNT_PAGE_SEARCH_INPUT)
    find_input.send_keys(game_title)
    page.element_invisible(AdminApplicationsPageLocators.THROBBER, timeout=10.0)
    with allure.step(f'Ищем игру {game_title} в результатах поиска'):
        app_list = page.driver.find_elements(*AdminApplicationsPageLocators.APPLICATIONS)
        found_values = []
        for app in app_list:
            found_values.append(app.text)
    assert game_title in found_values, f'В результатах поиска нет игры {game_title}'


@allure.step('Фильтрация приложений в админке по статусу приложения и черновика')
def filtration_apps(page, role):
    """Метод для фильтрации приложений в админке по статусу приложения и черновика"""

    if role == 'dev':
        select = page.get_visible_element(AdminApplicationsPageLocators.SELECT_DEV)
        filter_button = page.get_present_element(AdminApplicationsPageLocators.FILTER_BUTTON_DEV)
    else:
        select = page.get_visible_element(AdminApplicationsPageLocators.SELECT_ADMIN)
        filter_button = page.get_present_element(AdminApplicationsPageLocators.FILTER_BUTTON_ADMIN)
    page.click_through(select)
    page.click_through(filter_button)
    status_list = page.driver.find_elements(*AdminApplicationsPageLocators.STATUS)
    page.element_invisible(AdminApplicationsPageLocators.THROBBER, timeout=10.0)
    found_values = [status.text for status in status_list]
    assert all(
        filter_button.text in status for status in found_values
    ), f'Ожидаемый статус всех отфильтрованных приложений {filter_button.text}, полученный список: {found_values}'


@allure.step('Запуск AB-эксперимента от роли {role}')
def launch_ab_experiment(config, ab_exp_page, role):
    """Метод для запуска ab-эксперимента разработчиком и админом"""

    with allure.step('Загрузка иконки'):
        path_to_icon = './data/admin_draft_files/ab_icon.png'
        path_to_cover = './data/admin_draft_files/ab_cover.png'
        upload_file(ab_exp_page.button_icon_attach_control, path_to_icon)
    with allure.step('Ожидание, что лоадер загрузки невидим'):
        ab_exp_page.element_invisible(AdminDraftPageABExperimentLaunch.THROBBER, timeout=15.0)
    with allure.step('Загрузка обложки'):
        upload_file(ab_exp_page.button_cover_attach_control, path_to_cover)
    with allure.step('Ожидание, что лоадер загрузки невидим'):
        ab_exp_page.element_invisible(AdminDraftPageABExperimentLaunch.THROBBER, timeout=15.0)
    with allure.step('Отправить на модерацию'):
        ab_exp_page.button_send_to_moderation.click()
    with allure.step('Проверка, что эксперимент отправлен на модерацию'):
        ab_exp_page.get_visible_element(AdminDraftPageABExperimentLaunch.STATUS_TITLE_MODERATION)
    if role == 'dev':
        cancel_experiment_moderation(ab_exp_page)
    else:
        with allure.step('Клик по кнопке "Пропустить проверки"'):
            ab_exp_page.element_clickable(
                AdminDraftPageABExperimentLaunch.ACCEPT_CHECKS_BUTTON, timeout=define_timeout(config)
            ).click()
        with allure.step('Клик по кнопке "Принять"'):
            ab_exp_page.element_clickable(
                AdminDraftPageABExperimentLaunch.ACCEPT_BUTTON, timeout=define_timeout(config)
            ).click()
        with allure.step('Клик на ОК в окне подтверждения'):
            ab_exp_page.element_clickable(
                AdminDraftPageABExperimentLaunch.BUTTON_OK, timeout=define_timeout(config)
            ).click()
            ab_exp_page.driver.refresh()
            ab_exp_page.element_invisible(AdminDraftPageABExperimentLaunch.THROBBER, timeout=10.0)
        with allure.step('Клик по кнопке "Принять эксперимент"'):
            button_accept_experiment = ab_exp_page.element_clickable(
                AdminDraftPageABExperimentLaunch.ACCEPT_EXPERIMENT_BUTTON, timeout=define_timeout(config)
            )
            ab_exp_page.scroll_to_click(button_accept_experiment)
        with allure.step('Клик на ОК в окне подтверждения'):
            ab_exp_page.element_clickable(
                AdminDraftPageABExperimentLaunch.BUTTON_OK, timeout=define_timeout(config)
            ).click()
        with allure.step('Алерт, подтверждающий запуск эксперимента'):
            ab_exp_page.get_visible_element(AdminDraftPageABExperimentLaunch.ALERT)
            ab_exp_page.driver.refresh()
        with allure.step(
            'Проверка, что после запуска эксперимента осуществился возврат на главную страницу AB-тестирования'
        ):
            ab_exp_page.driver.refresh()
            found_page = ab_exp_page.get_visible_elements(AdminDraftPageABExperimentLaunch.ABT_WIDGETS, timeout=10.0)
            assert (
                found_page
            ), 'Ожидали переход на главную страницу AB-тестирования. Нужно убедиться руками в админке, что эксперимент был принят и запущен'


@allure.step('Отключение фильтра удаленных черновиков в админке')
def disable_draft_filtering(page):
    """Метод для отключения фильтра удаленных черновиков в админке"""

    with allure.step('Клик в кнопку меню'):
        page.get_visible_element(AdminApplicationsPageLocators.APPLICATIONS_LIST)
        page.element_clickable(AdminApplicationsPageLocators.MENU_BUTTON, timeout=10.0).click()
    with allure.step('Выключение чекбокса "Скрыть удаленные приложения" в выпадающем меню'):
        checkbox = page.get_present_element(AdminApplicationsPageLocators.HIDE_DRAFTS_CHECKBOX)
        page.click_through(checkbox)
        page.element_invisible(AdminApplicationsPageLocators.THROBBER, timeout=10.0)


@allure.step('Создание черновика кнопкой "Добавить приложение"')
def create_app(page):
    """Метод для добавления черновика приложения кнопкой "Добавить приложение" в хедере админки"""

    with allure.step('Клик в кнопку "Добавить приложение" в хедере админки'):
        page.element_clickable(AdminDevPageLocators.DEV_ACCOUNT_PAGE_CREATE_APP_BUTTON, timeout=10.0).click()
    with allure.step('Инициализация проверок для страницы черновика'):
        return EditingDraftMethods(page.driver)


@allure.step('Проверка загруженных материалов {image_type}')
def check_uploaded_materials(page, image_type, expected_num_of_images):
    if image_type == 'screenshots':
        materials = page.get_present_elements(AdminDraftPageUploadFiles.ATTACH_SCREENSHOT)
    else:
        materials = page.get_present_elements(AdminDraftPageUploadFiles.ATTACH_ICON_AND_COVER)
    num_of_uploaded_materials = len(materials)
    assert (
        expected_num_of_images == num_of_uploaded_materials
    ), f'Ожидали, что число загруженных материалов будет для {image_type} будет - {expected_num_of_images}, но текущее число - {num_of_uploaded_materials}'


@allure.step('Удаление активного ab-билда')
def remove_active_request_for_ab_build(draft_page):
    """Метод для удаления застрявшей заявки на AB-эксперимент версии билда"""

    remove_button = draft_page.driver.find_elements(*AdminDraftPageBuildExpLaunch.DELETE_REQUEST_BUTTON)
    if remove_button:
        with allure.step('Удаляем заявку'):
            remove_button[0].click()
            draft_page.get_visible_element(AdminDraftPageBuildExpLaunch.OLD_VERSION_ALERT)
            draft_page.driver.refresh()
            draft_page.get_visible_element(AdminDraftPageBuildExpLaunch.MAIN_PAGE_LANDING, timeout=6.0)
