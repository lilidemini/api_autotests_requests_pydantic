import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.games import GAME_HEDGIES_APP_ID
from pages.app_pages import AppPage
from utilities.common.skip_testing_entity import skip_some_pages_for_distrib_services
from data.langs_domains import ALL_REAL_LANGS
from data.services_config_data import MAIN_SERVICES, DEFAULT_SERVICE_LIST, DISTRIB_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.catalogue.international_mapping import test_multilang_i_page_click_mapping
from pages.catalogue.catalogue_pages import CataloguePage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', ALL_REAL_LANGS[:4])
@pytest.mark.parametrize('name', ['category', 'editors_choice', 'tag', 'header_logo', 'all_games'])
@allure.description('Проверка переходов в каталоге на международке')
@allure.severity(severity_level='NORMAL')
def test_multilang_catalogue_pages_click(driver, config, name, lang):
    skip_some_pages_for_distrib_services(driver, name)
    with allure.step(f'Открытие страницы каталога с lang={lang}'):
        driver.get(config.start_url(lang=lang, url=config.MAIN_URL_COM, straight=True))
        main_page = CataloguePage(driver)
    main_page.open_sidebar_if_needed()
    with allure.step(f'Получение элемента на странице {name}'):
        catalogue_page = main_page.change_catalogue_page(new_page=name)
    catalogue_page.scroll_screens(2)
    catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', ALL_REAL_LANGS[:4])
@allure.description(test_multilang_i_page_click_mapping)
@allure.severity(severity_level='NORMAL')
def test_multilang_i_page_click(driver, config, lang):
    with allure.step(f'Открытие страницы каталога с lang={lang}'):
        driver.get(
            config.start_url(url=config.MAIN_URL_COM, lang=lang, params={'game-id': f'{GAME_HEDGIES_APP_ID}:no'})
        )
        catalogue_page = CataloguePage(driver)
    game_card = catalogue_page.get_game_card_by_id(GAME_HEDGIES_APP_ID)
    catalogue_page.open_app_page(game_card=game_card)
    game_modal = AppPage(driver)
    soft = SoftAsserts()
    game_modal.soft_check_elements_on_app_page(soft_assert=soft)
    soft.assert_all()
