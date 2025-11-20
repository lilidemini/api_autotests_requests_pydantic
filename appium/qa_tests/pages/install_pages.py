import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.catalogue.catalogue_pages import CommonCataloguePage
from locators.catalogue_page_locators import CataloguePageLocators
from locators.install_page_locators import InstallPageLocators
from utilities.common.utils import get_navbar_elements


class InstallPage(CommonCataloguePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            InstallPageLocators.INSTALL_PAGE, 10
        ), f'Не нашли элемент с локатором {InstallPageLocators.INSTALL_PAGE}'

    @allure.step('Проверка элементов страницы Профиля под залогином')
    def soft_check_install_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы install софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        soft_assert.assert_true(
            self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING),
            f'Не нашли онбординг с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING}',
        )
        soft_assert.assert_true(
            self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_TITLE),
            f'Не нашли заголовок в онбординге с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_SUBTITLE),
            f'Не нашли подзаголовок в онбординге с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_SUBTITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_INSTALL_BUTTON),
            f'Не нашли кнопку "Добавить на домашний экран" в онбординге с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_INSTALL_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_DOTS),
            f'Не нашли точки слайдов в онбординге с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_DOTS}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_BUTTON_PREV),
                f'Не нашли кнопку переключения слайдов назад с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_BUTTON_PREV}',
            )
            soft_assert.assert_true(
                self.is_element_present(InstallPageLocators.INSTALL_PAGE_ONBOARDING_BUTTON_NEXT),
                f'Не нашли кнопку переключения слайдов вперед с локатором {InstallPageLocators.INSTALL_PAGE_ONBOARDING_BUTTON_NEXT}',
            )

    @allure.step('Получение элементов навбара')
    def get_navbar_elements(self):
        """Acquires navbar elements"""
        return get_navbar_elements(self.driver, CataloguePageLocators.HEADER)
