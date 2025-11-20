import allure
import pytest

from locators.catalogue_page_locators import CataloguePageLocators
from utilities.metrika.request_and_metrika import get_log_by_regex
from data.langs_domains import DEFAULT_LANGS

from mapping.catalogue_sidebar_mapping import (
    test_metrika_sidebar_show_and_hide_mapping,
    test_sidebar_width_changes_on_hover_mapping,
)

from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import MAIN_SERVICES


@pytest.mark.applicable_services(
    *MAIN_SERVICES
)  # TODO: расширить на все домены после раскатки тоггла FEATURETOGGLES-25321
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_sidebar_show_and_hide_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_sidebar_show_and_hide(driver, lang, config):
    show_pattern = r'type=show_left_panel(?=.*/block=left-panel)'
    hide_pattern = r'type=hide_left_panel(?=.*/block=left-panel)'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    with allure.step('Поиск события показа сайдбара'):
        assert get_log_by_regex(
            driver, post_data_pattern=show_pattern
        ), f'Событие {show_pattern} должно отправляться при открытии сайдбара'
    with allure.step('Скрытие сайдбара - убираем мышку с сайдбара'):
        main_content = catalogue_page.get_visible_element(CataloguePageLocators.DESKTOP_MAIN_SECTION)
        catalogue_page.hover_element(main_content)
    with allure.step('Поиск события скрытия сайдбара'):
        assert get_log_by_regex(
            driver, post_data_pattern=hide_pattern
        ), f'Событие {hide_pattern} должно отправляться при скрытии сайдбара'


@pytest.mark.applicable_services(
    *MAIN_SERVICES
)  # TODO: расширить на все домены после раскатки тоггла FEATURETOGGLES-25321
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_sidebar_width_changes_on_hover_mapping)
@allure.severity(severity_level='CRITICAL')
def test_sidebar_width_changes_on_hover(driver, lang, config):
    """
    Тест проверяет, что ширина сайдбара увеличивается при наведении мыши
    """
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    initial_width = catalogue_page.get_sidebar_width()
    catalogue_page.open_sidebar_if_needed()
    expanded_width = catalogue_page.get_sidebar_width()
    with allure.step('Проверяем, что ширина сайдбара увеличилась'):
        assert expanded_width > initial_width, (
            f'Ширина сайдбара после наведения ({expanded_width}px) должна быть больше '
            f'первоначальной ширины ({initial_width}px)'
        )
