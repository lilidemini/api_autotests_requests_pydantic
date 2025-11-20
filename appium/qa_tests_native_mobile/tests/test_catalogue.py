import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from webview.pages.catalogue_pages import CataloguePages


@allure.description('Проверка старта каталога в приложении')
def test_app_launch(driver, skip_welcome_screen):
    catalogue = CataloguePages(driver)
    soft = SoftAsserts()
    catalogue.soft_check_catalogue_elements(soft_assert=soft)
    soft.assert_all()
