import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.dist_app_page_locators import DistAppPageLocators
from locators.game_page_locators import PlayhopGamePageLocators, GamePageLocators
from pages.game_pages import CommonGamePage


class DistAppPage(CommonGamePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.game_frame = self.get_visible_element(DistAppPageLocators.GAME_FRAME)
        self.click_through(self.game_frame)  # click to skip splash screen

    @allure.step('Проверка элементов страницы приложения')
    def common_soft_check_elements_dist_app_page(self, soft_assert: SoftAsserts):
        soft_assert.assert_false(
            self.is_element_present(PlayhopGamePageLocators.GUARD_DIALOGUE, 5),
            f'На странице {self.driver.service_config.paths.dist_app} не должно быть стартового гарда, показался гард {PlayhopGamePageLocators.GUARD_DIALOGUE}',
        )

    @allure.step('Проверка элементов страницы приложения')
    def soft_check_elements_dist_app_page(self, soft_assert: SoftAsserts):
        self.common_soft_check_elements_dist_app_page(soft_assert)
        soft_assert.assert_true(
            self.is_element_present(DistAppPageLocators.HEADER),
            f'Не нашли хедер с локатором {DistAppPageLocators.HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(DistAppPageLocators.HEADER_GAME_TITLE),
            f'Не нашли название игры в хедере {DistAppPageLocators.HEADER_GAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(DistAppPageLocators.HEADER_FULLSCREEN),
            f'Не нашли кнопку фуллскрина в хедере {DistAppPageLocators.HEADER_FULLSCREEN}',
        )
        soft_assert.assert_true(
            self.is_element_present(DistAppPageLocators.HEADER_BALANCE),
            f'Не нашли иконку портальной валюты в хедере {DistAppPageLocators.HEADER_BALANCE}',
        )
        soft_assert.assert_false(
            self.is_element_present(GamePageLocators.HEADER_MENU, timeout=1),
            f'В шапке отображается кнопка меню с локатором {GamePageLocators.HEADER_MENU}',
        )
        soft_assert.assert_false(
            self.is_element_present(GamePageLocators.HEADER_SERVICE_LOGO, timeout=1),
            f'В шапке отображается логотип с локатором {GamePageLocators.HEADER_SERVICE_LOGO}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_false(
                self.is_element_present(GamePageLocators.HEADER_DISABLE_ADV_BUTTON, timeout=1),
                f'В шапке отображается кнопка отключения рекламы с локатором {GamePageLocators.HEADER_DISABLE_ADV_BUTTON}',
            )

    @allure.step('Проверка элементов страницы приложения')
    def soft_check_reduced_dist_app_page(self, soft_assert: SoftAsserts):
        self.common_soft_check_elements_dist_app_page(soft_assert)
        soft_assert.assert_false(
            self.is_element_present(DistAppPageLocators.HEADER),
            f'Нашли хедер с локатором {DistAppPageLocators.HEADER}, а его быть не должно',
        )
        soft_assert.assert_false(
            self.is_element_present(DistAppPageLocators.HEADER_GAME_TITLE),
            f'Нашли название игры в хедере {DistAppPageLocators.HEADER_GAME_TITLE}, а его быть не должно',
        )
        soft_assert.assert_false(
            self.is_element_present(DistAppPageLocators.HEADER_FULLSCREEN),
            f'Нашли кнопку фуллскрина в хедере {DistAppPageLocators.HEADER_FULLSCREEN}, а его быть не должно',
        )
        soft_assert.assert_false(
            self.is_element_present(DistAppPageLocators.HEADER_BALANCE),
            f'Нашли иконку портальной валюты в хедере {DistAppPageLocators.HEADER_BALANCE}, а его быть не должно',
        )

    @allure.step('Проверка некликабельности кнопки тайтла в шапке страницы')
    def check_disabled_title(self):
        """Проверяем, что кнопка тайтла игры в хедере страницы /dist-app не кликабельна"""

        with allure.step('Клик в тайтл игры в хедере'):
            self.get_visible_element(DistAppPageLocators.HEADER_GAME_TITLE).click()
        with allure.step('Проверяем, что хэш попапа #info не добавлен в url'):
            opened_url = self.driver.current_url
            assert '#info' not in opened_url, (
                f'После клика в тайтл игры в хедере - в url проставился хэш попапа c информацией об игре, '
                f'фактический урл {opened_url}'
            )
        with allure.step('Проверяем, что попап с информацией об игре не открылся по клику'):
            self.wait_element_not_to_appear(GamePageLocators.APP_POPUP)
