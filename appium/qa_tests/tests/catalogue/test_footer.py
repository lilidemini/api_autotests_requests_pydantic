import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import DEFAULT_LANGS
from data.legal_documents import FOOTER_LEGAL_DOCUMENTS_PER_SERVICE
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES, XSOLLA_AUTH_SERVICES, ServiceNames
from mapping.catalogue.footer_mapping import (
    test_footer_legal_document_link_mapping,
    test_footer_main_elements_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.external_elements_locators_pages import FooterElement
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_footer_main_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_footer_main_elements(driver, platform, config):
    expected_links_count = 4
    with allure.step('Открытие страницы категории "Популярные"'):
        driver.get(config.start_url(url=config.EDITORS_CHOICE_URL))
        hide_shortcut_popup(driver)
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_to_bottom()
    with allure.step('Проверка футера'):
        footer_page = FooterElement(driver)
        actual_links_count = footer_page.get_links_count()
        soft = SoftAsserts()
        footer_page.soft_check_footer_elements(soft_assert=soft)
        footer_page.soft_check_shortcut_block_elements_on_footer(soft_assert=soft)
        soft.assert_true(
            actual_links_count == expected_links_count,
            f'Ожидали получить {expected_links_count} ссылки в футере',
        )
        soft.assert_all()
        if driver.games_service not in XSOLLA_AUTH_SERVICES:
            clickables = [footer_page.get_copyright_organization_data()]
            if driver.games_service == ServiceNames.YANDEX:
                clickables.append(footer_page.get_partner_block_button())
            for clickable_element in clickables:
                current_open_pages = catalogue_page.get_current_windows()
                clickable_element.click()
                catalogue_page.new_window_opened(
                    current_open_pages
                ), 'Ожидалось открытие новой страницы с ссылкой "{{clickable_element.get_attribute("href")}}"'
                catalogue_page.switch_to_window(-1)
                driver.close()
                catalogue_page.switch_to_window(0)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_footer_legal_document_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_footer_legal_document_link(driver, config, platform, lang):
    with allure.step('Открытие категории "Популярные"'):
        driver.get(config.start_url(lang=lang, url=config.EDITORS_CHOICE_URL))
        hide_shortcut_popup(driver)
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_to_bottom()
        FooterElement(driver)
    for name_footer_url, expected_data in FOOTER_LEGAL_DOCUMENTS_PER_SERVICE[driver.games_service][lang].items():
        catalogue_page.switch_to_window(0)
        catalogue_page.check_legal_documents(expected_data, name_footer_url)
        driver.close()  # закрыть окно с документацией
