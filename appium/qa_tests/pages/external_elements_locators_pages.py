from types import MethodType

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.string_methods import remove_last_slash
from utilities.seo.seo_helpers import get_seo_script_json
from data.breadcrumbs_data import BreadcrumbsPages
from data.services_config_data import ServiceNames, XSOLLA_AUTH_SERVICES
from locators.external_elements_locators import (
    ExternalElementsLocators,
    PlayhopExternalElementsLocators,
    BreadcrumbsElementLocators,
)
from locators.footer_locators import FooterLocators
from pages.base_pages import BasePage
from data.page_elements import (
    ANIMATED_LOGO_SRC_PLAYHOP,
    ANIMATED_LOGO_SRC,
)
from utilities.common.compare_screenshots import crop_screenshot
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import clear_input


def reinit_clear_method(obj):
    obj.clear = MethodType(clear_input, obj)


class ShortcutPopupElement:
    """Factory for ShortcutPopupElement"""

    def __new__(cls, driver):
        return (
            PlayhopShortcutPopupElement(driver)
            if getattr(driver, 'is_int_service', False)
            else GamesShortcutPopupElement(driver)
        )


class FooterElement:
    """Factory for BalanceModalTooltipElement"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopFooter(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesFooter(driver, *args, **kwargs)
        )


class GamesShortcutPopupElement(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            ExternalElementsLocators.SHORTCUT_MOBILE_ANDROID_POPUP, 30
        ), f'Не нашли попап выноса ярылка с локатором {ExternalElementsLocators.SHORTCUT_MOBILE_ANDROID_POPUP}'

    @allure.step('Проверка попапа выноса ярлыка')
    def soft_check_shortcut_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа выноса ярлыка софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(ExternalElementsLocators.INSTALL_BUTTON),
            f'Не нашли кнопку "Добавить" с локатором {ExternalElementsLocators.INSTALL_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(ExternalElementsLocators.LATER_BUTTON),
            f'Не нашли кнопку "Позже" с локатором {ExternalElementsLocators.LATER_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(ExternalElementsLocators.TEXT),
            f'Не нашли текст о выносе ярлыка с локатором {ExternalElementsLocators.TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(ExternalElementsLocators.ANIMATED_LOGO),
            f'Не нашли анимированное лого с локатором {ExternalElementsLocators.ANIMATED_LOGO}',
        )

    @allure.step('Нажатие на кнопку "Позже" в попапе выноса ярлыка')
    def click_later_button(self):
        self.element_clickable(ExternalElementsLocators.CLOSE_BUTTON_ANDROID).click()

    @allure.step('Нажатие на кнопку "Добавить" в попапе выноса ярлыка')
    def click_install_button(self):
        self.element_clickable(ExternalElementsLocators.INSTALL_BUTTON).click()

    @allure.step('Проверка отсутствия попапа выноса ярлыка')
    def check_invisible(self):
        return self.element_invisible(ExternalElementsLocators.SHORTCUT_DESKTOP_POPUP)

    def prepare_for_screenshots(self):
        logo = self.get_visible_element(ExternalElementsLocators.ANIMATED_LOGO)
        assert logo.get_attribute('src') == ANIMATED_LOGO_SRC, 'Поменялась ссылка на s3 в картинке шортката'
        self.driver.execute_script("""arguments[0].setAttribute('hidden','"true"')""", logo)

    @allure.step('Получение текста из попапа выноса ярлка')
    def get_popup_text(self):
        return self.get_visible_element(ExternalElementsLocators.TEXT).text

    @allure.step('Получение элемента попапа выноса ярлка')
    def get_popup_element(self):
        return self.get_visible_element(ExternalElementsLocators.SHORTCUT_MOBILE_ANDROID_POPUP)

    @crop_screenshot((15, 15, 386, 145))
    def screenshot(self, name):
        return super().screenshot(name)


class PlayhopShortcutPopupElement(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PlayhopExternalElementsLocators.SHORTCUT_ANDROID_POPUP, 30
        ), f'Не нашли попап выноса ярылка с локатором {PlayhopExternalElementsLocators.SHORTCUT_ANDROID_POPUP}'

    def soft_check_shortcut_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа выноса ярлыка софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(PlayhopExternalElementsLocators.INSTALL_BUTTON),
            f'Не нашли кнопку "Добавить" с локатором {PlayhopExternalElementsLocators.INSTALL_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopExternalElementsLocators.LATER_BUTTON),
            f'Не нашли кнопку "Позже" с локатором {PlayhopExternalElementsLocators.LATER_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopExternalElementsLocators.TEXT),
            f'Не нашли текст о выносе ярлыка с локатором {PlayhopExternalElementsLocators.TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopExternalElementsLocators.ANIMATED_LOGO),
            f'Не нашли анимированное лого с локатором {PlayhopExternalElementsLocators.ANIMATED_LOGO}',
        )

    @allure.step('Клик на кнопку "Позже" в попапе выноса ярлыка')
    def click_later_button(self):
        self.element_clickable(ExternalElementsLocators.CLOSE_BUTTON_ANDROID).click()

    @allure.step('Проверка, что попап исчез')
    def check_invisible(self):
        return self.element_invisible(PlayhopExternalElementsLocators.SHORTCUT_DESKTOP_POPUP)

    def click_install_button(self):
        self.element_clickable(PlayhopExternalElementsLocators.INSTALL_BUTTON).click()

    def prepare_for_screenshots(self):
        if self.driver.games_service == ServiceNames.PLAYHOP:
            logo = self.get_visible_element(PlayhopExternalElementsLocators.ANIMATED_LOGO)
            assert logo.get_attribute('src') == ANIMATED_LOGO_SRC_PLAYHOP, 'Поменялась ссылка на s3 в картинке шортката'
            self.driver.execute_script("""arguments[0].setAttribute('hidden','"true"')""", logo)

    def get_popup_text(self):
        return self.get_visible_element(ExternalElementsLocators.TEXT).text

    def get_popup_element(self):
        return self.get_visible_element(PlayhopExternalElementsLocators.SHORTCUT_ANDROID_POPUP)

    @crop_screenshot((15, 15, 386, 145))
    def screenshot(self, name):
        return super().screenshot(name)


class GamesFooter(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            FooterLocators.FOOTER_BLOCK, 15
        ), f'Не нашли футер с локатором {FooterLocators.FOOTER_BLOCK}'

    def soft_check_footer_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки элементов футера софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_PARTNERS_BLOCK),
            f'Не нашли блок "Разработчикам" с локатором {FooterLocators.FOOTER_PARTNERS_BLOCK}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_IMAGE),
            f'Не нашли картинку в блоке "Разработчикам" с локатором {FooterLocators.FOOTER_IMAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_PARTNERS_BLOCK_HEADER),
            f'Не нашли заголовок блока "Разработчикам" с локатором {FooterLocators.FOOTER_PARTNERS_BLOCK_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_PARTNERS_BLOCK_TEXT),
            f'Не нашли текст в блоке "Разработчикам" с локатором {FooterLocators.FOOTER_PARTNERS_BLOCK_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_PARTNERS_BUTTON),
            f'Не нашли кнопку "Подробнее" в блоке "Разработчикам" с локатором {FooterLocators.FOOTER_PARTNERS_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_COPYRIGHT),
            f'Не нашли блок копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_COPYRIGHT_DATES),
            f'Не нашли даты в блоке копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT_DATES}',
        )
        soft_assert.assert_true(
            self.is_element_present(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK),
            f'Не нашли информацию о компании в блоке копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT_DATA_LINK}',
        )
        soft_assert.assert_true(
            self.are_elements_visible(FooterLocators.FOOTER_LINKS_EXACT_LINK),
            f'Не нашли ссылки в футере (Пользовательское соглашение и т.д.) с локатором {FooterLocators.FOOTER_LINKS_EXACT_LINK}',
        )

    def soft_check_shortcut_block_elements_on_footer(self, soft_assert: SoftAsserts):
        """Метод, для проверки элементов блока выноса ярлыка в футере софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BLOCK),
                f'Не нашли блок выноса ярлыка с локатором {FooterLocators.FOOTER_SHORTCUT_BLOCK}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BUTTON),
                f'Не нашли кнопку "Вынести ярлык" с локатором {FooterLocators.FOOTER_SHORTCUT_BUTTON}',
            )

    def get_links_count(self):
        return len(self.get_visible_elements(FooterLocators.FOOTER_LINKS_EXACT_LINK))

    def get_copyright_organization_data(self):
        return self.get_visible_element(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK)

    def get_partner_block_button(self):
        return self.get_visible_element(FooterLocators.FOOTER_PARTNERS_BUTTON)


class PlayhopFooter(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            FooterLocators.FOOTER_BLOCK, 15
        ), f'Не нашли элемент с локатором {FooterLocators.FOOTER_BLOCK}'

    def soft_check_footer_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки элементов футера софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        if self.driver.games_service in XSOLLA_AUTH_SERVICES:
            self.element_invisible(FooterLocators.FOOTER_COPYRIGHT)
            self.element_invisible(FooterLocators.FOOTER_COPYRIGHT_DATES)
            self.element_invisible(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK)
        else:
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_COPYRIGHT),
                f'Не нашли блок копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_COPYRIGHT_DATES),
                f'Не нашли даты в блоке копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT_DATES}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK),
                f'Не нашли информацию о компании в блоке копирайта с локатором {FooterLocators.FOOTER_COPYRIGHT_DATA_LINK}',
            )
        soft_assert.assert_true(
            self.are_elements_visible(FooterLocators.FOOTER_LINKS_EXACT_LINK),
            f'Не нашли ссылки в футере (Пользовательское соглашение и т.д.) с локатором {FooterLocators.FOOTER_LINKS_EXACT_LINK}',
        )
        soft_assert.assert_false(
            self.is_element_present(FooterLocators.FOOTER_PARTNERS_BLOCK_HEADER, timeout=1),
            f'Обнаружен блок "Разработчикам" с локатором {FooterLocators.FOOTER_PARTNERS_BLOCK_HEADER}',
        )

    def soft_check_shortcut_block_elements_on_footer(self, soft_assert: SoftAsserts):
        """Метод, для проверки элементов блока выноса ярлыка в футере софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BLOCK),
                f'Не нашли блок выноса ярлыка с локатором {FooterLocators.FOOTER_SHORTCUT_BLOCK}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BLOCK_HEADER),
                f'Не нашли заголовок блока выноса ярлыка с локатором {FooterLocators.FOOTER_SHORTCUT_BLOCK_HEADER}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BLOCK_TEXT),
                f'Не нашли описание в блоке выноса ярлыка с локатором {FooterLocators.FOOTER_SHORTCUT_BLOCK_TEXT}',
            )
            soft_assert.assert_true(
                self.is_element_present(FooterLocators.FOOTER_SHORTCUT_BUTTON),
                f'Не нашли кнопку "Вынести ярлык" с локатором {FooterLocators.FOOTER_SHORTCUT_BUTTON}',
            )

    def get_links_count(self):
        return len(self.get_visible_elements(FooterLocators.FOOTER_LINKS_EXACT_LINK))

    def get_copyright_organization_data(self):
        if self.driver.games_service in XSOLLA_AUTH_SERVICES:
            return self.element_invisible(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK)
        else:
            return self.get_visible_element(FooterLocators.FOOTER_COPYRIGHT_DATA_LINK)


class BreadcrumbsElements(BasePage):

    @allure.step('Проверка редиректа из элемента Breadcrumbs')
    def check_redirect_element_in_breadcrumbs(self, config, lang, index, page):
        self.switch_to_window(0)
        self.scroll_to_see(BreadcrumbsElementLocators.PAGE_DESCRIPTION_BREADCRUMBS)
        element = self.get_present_elements(BreadcrumbsElementLocators.PAGE_DESCRIPTION_BREADCRUMBS_ROOT)[index]
        self.click_through(element)
        assert len(self.driver.window_handles) > 1, 'Не открылось ожидаемое окно из элемента Breadcrumbs'
        self.switch_to_window(1)
        self.wait_url_does_not_include('redir-data', timeout=15.0)  # необходимо для того, чтобы урл очистился
        opened_root_element_url = self.driver.current_url
        expected_main_url = self.get_expected_url_for_breadcrumbs(config, lang, page)
        assert (
            opened_root_element_url == expected_main_url
        ), f'Ссылка {opened_root_element_url} в урле не совпадает с ожидаемой {expected_main_url}'
        self.driver.close()

    @allure.step('Проверка соответствия ссылки в микроразметке ожидаемой ссылке')
    def check_link_in_breadcrumbs_and_link_in_json_ld(self, config, lang, index: int, page):
        self.switch_to_window(0)  # возвращаемся на предыдущую вкладку
        json_data = get_seo_script_json(self.driver)
        item_list = []
        for type_element in json_data:
            if type_element.get('@type') == 'BreadcrumbList':
                item_list = type_element.get('itemListElement', [])
                break
        script_root_link = item_list[index]['item']['@id']
        expected_main_url = self.get_expected_url_for_breadcrumbs(config, lang, page, seo_script=True)
        assert (
            script_root_link == expected_main_url
        ), f'Ссылка в микроразметке {script_root_link} не совпадает с ожидаемой {expected_main_url}'

    @allure.step('Готовим ожидаемый url для хлебных крошек, в зависимости от страницы')
    def get_expected_url_for_breadcrumbs(self, config, lang, page: str, seo_script=False):
        main_url = config.MAIN_URL if lang == 'ru' else config.MAIN_URL_COM
        match page:
            case BreadcrumbsPages.HUB_TAGS_PAGE:
                return (
                    ServiceURLBuilder(config, url=main_url)
                    .add_path_segment(f'{config.service_config.paths.tags}')
                    .remove_all_query_params()
                    .build()
                )
            case BreadcrumbsPages.HUB_CATEGORY_PAGE:
                return (
                    ServiceURLBuilder(config, url=main_url)
                    .add_path_segment(f'{config.service_config.paths.categories}')
                    .remove_all_query_params()
                    .build()
                )
            case BreadcrumbsPages.ALL_GAMES_PAGE:
                expected_url = ServiceURLBuilder(config, url=main_url).remove_all_query_params().build()
                if self.driver.is_int_service and seo_script:
                    # убираем последний символ ссылки (а это слеш) потому что в сео скрипте его нет
                    expected_url = remove_last_slash(expected_url)
                return expected_url
            case BreadcrumbsPages.PUZZLE_CATEGORY:
                main_url = config.PUZZLES_URL if lang == 'ru' else config.PUZZLES_URL_COM
                return ServiceURLBuilder(config, url=main_url).remove_all_query_params().build()
