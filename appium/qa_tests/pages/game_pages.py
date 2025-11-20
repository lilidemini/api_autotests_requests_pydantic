import time
from typing import Any

import allure
import pytest
from allure_commons.types import AttachmentType
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from retry import retry
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    JavascriptException,
)
from selenium.webdriver import ActionChains
from selenium.webdriver.remote.webelement import WebElement

from utilities.game.utils import disable_unexpected_alert
from data.adv_data import InterstitialAdvType
from data.games import TITLE_TAGS_GAME_PAGE_1212, SEO_DESCRIPTION_GAME_PAGE_1212
from locators.adv_locators import GoogleInstreamLocators, RewardedVideoLocators, InterstitialLocators, PopupAdvLocators
from locators.app_page_locators import AppPageLocators
from locators.external_elements_locators import (
    ExternalElementsLocators,
    PlayhopExternalElementsLocators,
)
from locators.game_page_locators import (
    GamePageElements,
    GamePageLocators,
    SimilarGamesLocators,
    PlayhopGamePageLocators,
    GamePagePurchaseModalLocators,
    GamePageDisablingAdsLocators,
    HubTagPageLocators,
)
from locators.main_page_locators import MainPageLocators
from locators.promo_locators import PromoOnboardingLocators
from locators.promocodes_locators import PromocodesLocators
from locators.purchase_dialogue_locators import ItemPurchaseDialogueLocators
from locators.sticky_banner_locators import StickyBannerLocators
from locators.twin_app_page_locators import TwinAppPageLocators
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.app_pages import AppPage
from pages.base_pages import BasePage
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from pages.currency.disabling_ads_dialog_pages import GamesMobileDisablingAdsDialog
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from pages.currency.inapp_dialogue_pages import InAppDialogue
from utilities.api_helpers.base_client import APIHelper
from utilities.api_helpers.helpers import get_auth_cookies
from utilities.common.compare_screenshots import crop_screenshot
from utilities.common.local_storage import LocalStorage
from utilities.common.string_methods import assert_text_pairs
from utilities.common.utils import is_kubr_domain
from utilities.common.utils import is_middle_layer, insert_data_into_locator
from utilities.common.utils import locator_compound_builder, select_locator_middle_layer
from utilities.distribution.utils import update_iframe_url
from utilities.game.rating_helpers import (
    get_rating_texts_data,
    check_rating_values,
    check_age_tag_values,
    check_service_name_values,
    check_rating_color_values,
)
from utilities.metrika.request_and_metrika import get_response_body_list_by_url
from utilities.seo.seo_helpers import collect_title_alt_pairs


class GamePage:
    """Factory for GamePage"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopGamePage(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesGamePage(driver, *args, **kwargs)
        )


class CommonGamePage(BasePage):
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    def __init__(self, driver):
        super().__init__(driver)

        if self.driver.is_mobile:  # на мобилке и десктопе разные модалки
            self.info_page_locator = GamePageElements.APP_POPUP
        else:
            self.info_page_locator = AppPageLocators.APP_PAGE_MODAL

    @allure.step('Ждём, когда исчезнет счётчик rewarded"')
    def wait_rewarded_video_button(self):
        """
        Ждём, когда исчезнет счётчик rewarded, и появится кнопка закрытия рекламы.
        На десктопе раскатан rewarded pcode, на тачах – обычный rewarded.
        """
        if self.driver.is_mobile:
            rv_counter_locator = RewardedVideoLocators.RV_AD_COUNTER_UNITED
        else:
            rv_counter_locator = RewardedVideoLocators.RV_PCODE_AD_COUNTER

        self.element_invisible(rv_counter_locator, 40)

    @allure.step('Закрытие rewarded рекламы в игре "1212!"')
    def close_rewarded_video_button_1212(self):
        """
        Закрываем ревардед рекламу в 1212.
        На десктопе раскатан rewarded pcode, на тачах – обычный rewarded.
        """

        if self.driver.is_mobile:
            close_button_locator = RewardedVideoLocators.RV_AD_CLOSE_BUTTON
        else:
            close_button_locator = RewardedVideoLocators.RV_PCODE_AD_CLOSE

        self.get_visible_element(close_button_locator)
        self.click_retry(close_button_locator)

    @allure.step('Закрытие мока rewarded рекламы в игре "1212!"')
    def close_mocked_rewarded_video_1212(self):
        """
        Закрываем мок ревардед рекламы в 1212.
        На десктопе раскатан rewarded pcode, на тачах – обычный rewarded.
        """
        self.get_visible_element(RewardedVideoLocators.RV_AD_CLOSE_BUTTON_MOCKED).click()

    @allure.step('Закрытие мока interstitial рекламы')
    def close_mocked_interstitial(self):
        """
        Закрываем мок intertitial рекламы.
        На десктопе раскатан rewarded pcode, на тачах – обычный rewarded.
        """
        self.get_visible_element(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE).click()

    @allure.step('Вызов rewarded рекламы через SDK')
    def trigger_rewarded_ad(self):
        """
        Вызываем веб rewarded рекламу через frame игры, дёргая метод sdk "YaGames.init().then(ysdk =>
        ysdk.adv.showRewardedVideo({}))". Подходит для РФ и международки.
        """
        self.get_visible_element(GamePageElements.GAME_FRAME)
        self.execute_sdk_script('YaGames.init().then(ysdk => ysdk.adv.showRewardedVideo({}))')

    @allure.step('Вызов interstitial рекламы через SDK')
    def trigger_interstitial_ad(self):
        """
        Вызываем веб interstitial рекламу через frame игры, дёргая метод sdk "YaGames.init().then(ysdk => ysdk.adv.showFullscreenAdv({}))".
        Подходит для РФ и международки.
        """
        self.get_visible_element(GamePageElements.GAME_FRAME)
        self.execute_sdk_script('YaGames.init().then(ysdk => ysdk.adv.showFullscreenAdv({}))')

    @allure.step('Ожидаем подтверждение о звуке, и, если есть, скрываем его')
    def waiting_sound_and_hide(self):
        if self.is_element_visible(RewardedVideoLocators.RV_GOOGLE_ADV_ACCEPT_SOUND, timeout=2):
            self.find_element_and_click(RewardedVideoLocators.RV_GOOGLE_ADV_ACCEPT_SOUND)

    @allure.step('Ждем когда исчезнет счетчик и закрываем рекламу (межнар ревардед)')
    def close_international_rewarded_video_button(self):
        """
        Сначала ждем что кончится таймер, потом закрываем межнар.
        Используем два селектора (пребид и гугл)
        """

        self.waiting_sound_and_hide()

        # Ищем GOOGLE блок рекламы со звуком со счётчиком внизу блока
        # https://jing.yandex-team.ru/files/lkitova/Снимок%20экрана%202024-03-06%20в%2023.01.40.png
        if self.driver.find_elements(*RewardedVideoLocators.RV_GOOGLE_SOUND_CONTAINER):
            with allure.step('Получаем Google рекламу со звуком'):
                if self.driver.find_elements(*RewardedVideoLocators.RV_GOOGLE_SOUND_COUNTER):
                    self.element_invisible(RewardedVideoLocators.RV_GOOGLE_SOUND_COUNTER, 30)
                elif self.driver.find_elements(*RewardedVideoLocators.RV_GOOGLE_SOUND_COUNTER_RU):
                    self.element_invisible(RewardedVideoLocators.RV_GOOGLE_SOUND_COUNTER_RU, 30)
                self.get_visible_element(RewardedVideoLocators.RV_GOOGLE_SOUND_CLOSE_BUTTON)
                self.click_retry(RewardedVideoLocators.RV_GOOGLE_SOUND_CLOSE_BUTTON)
                self.element_invisible(RewardedVideoLocators.RV_GOOGLE_SOUND_CLOSE_BUTTON)

        # Ищем GOOGLE блок рекламы без звука со счётчиком вверху блока
        # https://jing.yandex-team.ru/files/lkitova/Снимок%20экрана%202024-03-06%20в%2023.03.50.png
        elif self.driver.find_elements(*RewardedVideoLocators.RV_GOOGLE_COUNTER_1212):
            with allure.step('Получаем Google рекламу и закрываем ее'):
                self.element_invisible(RewardedVideoLocators.RV_GOOGLE_COUNTER_1212, 40)
                self.get_visible_element(RewardedVideoLocators.RV_GOOGLE_CLOSE_BUTTON)
                self.click_retry(RewardedVideoLocators.RV_GOOGLE_CLOSE_BUTTON)
                self.element_invisible(RewardedVideoLocators.RV_GOOGLE_CLOSE_BUTTON)

        # Ищем GOOGLE блок рекламы без звука со счётчиком вверху блока на весь экран
        # https://jing.yandex-team.ru/files/mveles/Screenshot%202024-05-13%20at%2016.10.07.png
        elif self.driver.find_elements(*RewardedVideoLocators.RV_GOOGLE_COUNTER_FULLSCREEN_1212):
            with allure.step('Получаем Google рекламу и закрываем ее'):
                self.element_invisible(RewardedVideoLocators.RV_GOOGLE_COUNTER_FULLSCREEN_1212, 40)
                self.get_visible_element(RewardedVideoLocators.RV_GOOGLE_FULLSCREEN_CLOSE_BUTTON)
                self.click_retry(RewardedVideoLocators.RV_GOOGLE_FULLSCREEN_CLOSE_BUTTON)
                self.element_invisible(RewardedVideoLocators.RV_GOOGLE_FULLSCREEN_CLOSE_BUTTON)
        else:
            pytest.fail('Не нашли ни одного подходящего блока рекламы.')

    @allure.step('Получение подарочного блока игры "1212!"')
    def get_gifts_blocks_list_1212(self):
        """
        Получаем список деталек, из которых состоят подарки за рекламу
        """
        self.switch_to_frame(GamePageElements.GAME_FRAME, from_default=True)
        return self.driver.find_elements(*RewardedVideoLocators.RV_GIFT_BLOCKS_1212)

    @allure.step('Проверка наличия РСЯ rewarded или Google/Instream Fullscreen рекламы')
    def is_rsya_or_google_fullscreen_displayed(self):
        """
        Метод нужен для проверки Google Rewarded рекламы (см. try_to_catch_international_rewarded_block_1212()).
        Вернет True если получил РСЯ rewarded или Google Fullscreen рекламу или Instream,
        а также если клик попал в игровую покупку
        """
        locators_to_check = [
            RewardedVideoLocators.RV_PCODE_AD_COUNTER,
            RewardedVideoLocators.RV_AD_COUNTER_UNITED,
            RewardedVideoLocators.RV_CLOSE,
            ItemPurchaseDialogueLocators.PURCHASE_DIALOGUE_HEADER,
            GoogleInstreamLocators.INSTREAM_IFRAME,
            InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE,
        ]

        for locator in locators_to_check:
            element_list = self.driver.find_elements(*locator)
            if element_list and element_list[0].is_displayed():
                return True

        return False

    @allure.step('Клик по РСЯ interstitial рекламе')
    def click_on_the_yandex_interstitial_desktop_ad(self):
        """
        Метод нужен для клика в любую десктопную interstitial РСЯ рекламу для дальнейшей проверки того, что по клику открывается сайт рекламодателя.
        """
        if self.driver.find_elements(*InterstitialLocators.MODAL_AD_QUESTION):
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name='Была показана реклама с опросом',
                attachment_type=AttachmentType.PNG,
            )
            pytest.fail('Была показана реклама с опросом')
        else:
            yandex_int_ad = self.get_visible_element(InterstitialLocators.MODAL_AD)
            self.click_element_offset(yandex_int_ad, x_offset=950, y_offset=100)

    @allure.step('Клик в rewarded Adsense')
    def click_on_the_adsense_rewarded_ad(self):
        """
        Метод нужен для клика в десктопный rewarded Adsense
        """
        # Пытаемся дать подтверждение о звуке, если оно есть
        frame = self.get_visible_element(locator=RewardedVideoLocators.RV_ADSENSE_INNER_FRAME)
        self.switch_to_frame(frame)
        self.waiting_sound_and_hide()

        if self.is_element_visible(RewardedVideoLocators.RV_ADSENSE_ADV_BUTTON, timeout=1):
            self.find_element_and_click(RewardedVideoLocators.RV_ADSENSE_ADV_BUTTON)
        elif self.is_element_visible(RewardedVideoLocators.RV_ADSENSE_ADV_TEXT_BUTTON, timeout=1):
            self.find_element_and_click(RewardedVideoLocators.RV_ADSENSE_ADV_TEXT_BUTTON)
        else:
            self.click_through(frame)

    @allure.step('Кликаем по sticky adsense и проверяем редирект')
    @retry(TimeoutException, tries=2, logger=None)  # помогает если контент стики не успел прогрузиться
    def click_on_adsense_sticky(self, sticky, config):
        """
        Метод нужен для клика в adsense стики.
        Сайт рекламодателя может открыться как в новой, так и в текущей вкладке.
        """
        self.click_element_offset(sticky, x_offset=25, y_offset=25)
        try:
            self.number_of_windows_to_be(num=2, timeout=5)
            self.switch_to_window(index=1)
        except TimeoutException:
            # adsense реклама может открыться как в новой, так и в текущей вкладке
            pass
        self.wait_url_does_not_include(config.MAIN_URL)

    @allure.step('Пытаемся не поймать РСЯ в ревардед рекламе (межнар)')
    def try_to_catch_international_rewarded_block_1212(self):
        """
        Сначала ищем счетчик у ревардед РСЯ или кнопку фуллскрин Google рекламы, если находим обновляем страницу.
        Пробуем 5 раз, на последней попытке валим тест
        Если не находим, переключаемся на фрейм зарубежного ревардеда
        """
        max_retries = 5
        for try_count in range(max_retries):
            if try_count == max_retries - 1:
                pytest.fail(
                    reason=f'После {max_retries} попыток не получили Google ревардед (только РСЯ или Google фулскрин). '
                    f'Проверьте руками на международке ревардед!'
                )

            if self.is_rsya_or_google_fullscreen_displayed():
                self.driver.refresh()
                self.wait_for_game_to_load()
                if self.driver.find_elements(*GamePageLocators.PLAY_BUTTON):
                    self.close_guard_dialogue()
                    self.element_invisible(GamePageLocators.PLAY_BUTTON)
                self.click_rewarded_video_1212()
            if self.driver.find_elements(*RewardedVideoLocators.RV_INTERNATIONAL_FRAME):
                if self.is_rsya_or_google_fullscreen_displayed():
                    continue
                self.get_visible_element(RewardedVideoLocators.RV_INTERNATIONAL_FRAME)
                self.switch_to_frame(RewardedVideoLocators.RV_INTERNATIONAL_FRAME)
                break

    @allure.step('Вызываем и открываем rewarded видео в игре "1212!"')
    def click_rewarded_video_1212(self, switch_to_fullscreen=False, distrib_page=False, distrib_url=''):
        disable_unexpected_alert(self.driver)
        self.get_visible_element(GamePageElements.GAME_FRAME)
        self.switch_to_frame(GamePageElements.GAME_FRAME)
        ls = LocalStorage(self.driver)
        initial_game_over_status = ls.wait_for_key_to_appear(key_to_wait='isGameOver')

        if initial_game_over_status == 'false':
            ls.set('isGameOver', 'true')
            if distrib_page:
                self.driver.switch_to.default_content()
                update_iframe_url(self.driver, distrib_url)
                self.get_visible_element(GamePageElements.GAME_FRAME)
                self.switch_to_frame(GamePageElements.GAME_FRAME)
            else:
                self.driver.refresh()
        if switch_to_fullscreen:
            self.driver.fullscreen_window()
        self.wait_for_game_to_load()
        self.element_invisible(SimilarGamesLocators.SIMILAR_GAMES_LOADER, timeout=20)  # дождаться блока similar games
        self.check_app_context(RewardedVideoLocators.RV_BUTTON_1212)
        self.get_visible_element(RewardedVideoLocators.RV_BUTTON_1212)
        time.sleep(1)

        try:
            self.click_retry(RewardedVideoLocators.RV_BUTTON_1212)
            self.driver.switch_to.default_content()
        except ElementClickInterceptedException:
            pytest.fail('Не удалось кликнуть на кнопку получения ревардеда')

    @allure.step('Проверка появления rewarded рекламы')
    def check_rewarded_ad_appeared(self, context=None):
        if context:
            self.check_app_context(
                RewardedVideoLocators.RV_PCODE_AD_COUNTER,
                timeout=1,
            )
        modal_ad = self.get_visible_element(RewardedVideoLocators.RV_PCODE_AD_COUNTER)
        assert modal_ad.is_displayed(), 'Модуль рекламы не видим пользователю'

    @allure.step('Ожидание завершения rewarded рекламы')
    def wait_until_rewarded_ends(self, context=None):
        self.check_rewarded_ad_appeared(context=context)
        counter = self.get_visible_element(RewardedVideoLocators.RV_PCODE_AD_COUNTER, timeout=5)

        def _get_counter_text():
            try:
                return counter.text
            except StaleElementReferenceException:
                return

        i = 0
        cnt = _get_counter_text()
        while not cnt == '1' and i < 40:
            time.sleep(0.5)
            i += 1
            cnt = _get_counter_text()
        return time.sleep(1)

    @allure.step('Проверка отображения Interstitial (Fullscreen) рекламы и ее закрытие')
    def wait_and_check_modal_ad(self, google_ad=False):
        adv = FullScreenModal(self.driver)
        adv_type = adv.get_interstitial_adv_type()

        if google_ad:
            assert adv_type in [
                InterstitialAdvType.GOOGLE,
                InterstitialAdvType.INSTREAM,
            ], f'Ожидали получить международную рекламу, но получили {adv_type}'
        else:
            expected_adv_type = adv.get_expected_rsya_adv_type()
            assert (
                adv_type == expected_adv_type
            ), f'Ожидали получить {expected_adv_type} рекламу, но получили {adv_type}'

        adv.close_adv_by_type(adv_type)

    @allure.step('Закрыть любую отображаемую на экране interstitial рекламу')
    def close_any_fullscreen_ad(self):
        adv = FullScreenModal(self.driver)
        adv_type = adv.get_interstitial_adv_type()
        adv.close_adv_by_type(adv_type)
        return adv_type

    @allure.step('Закрытие рекламы при ее наличии на странице')
    def close_ad_or_continue(self):
        """
        Утилитарный метод-защита для скрытия рекламы, если она присутствует на странице.
        Бывают случаи, когда она не появляется - тогда тест должен проходить дальше.
        """

        try:
            self.close_any_fullscreen_ad()
        except:
            print('No ad found on the page, continuing....')

    @allure.step('Закрыть видеорекламу Яндекс через JS-скрипт в консоли')
    def remove_yandex_video_container(self) -> bool:
        self.driver.switch_to.default_content()
        try:
            self.driver.execute_script("document.querySelector('.play-yandex-rewarded_video').remove();")
        except Exception:
            return False
        return True

    @allure.step('Показать видеорекламу Яндекс через JS-скрипт в консоли')
    def show_rewarded_video(self):
        self.switch_to_frame(GamePageElements.GAME_FRAME)

        result = ""
        error = None

        try:
            result = self.driver.execute_script(
                """
                return new Promise((resolve, reject) => {
                    window.___yaGamesSDK.adv.showRewardedVideo({
                        callbacks: {
                            onOpen: () => {
                                resolve('opened');
                            },
                            onError: (error) => {
                                reject(error);
                            }
                        }
                    });
                });
            """
            )
        except Exception as exception:
            error = exception

        return result, error

    @allure.step('Проверка, что отображается блок с рекламой, а не онбординг')
    def assert_adv_is_presented(self, locator: tuple, timeout: int = 10):
        try:
            self.get_visible_element(locator=locator, timeout=timeout)
        except (TimeoutException, AssertionError):
            with allure.step('Блок с рекламой не появился, проверка экрана онбординга'):
                if self.driver.find_elements(*PromoOnboardingLocators.PROMO_ONBOARDING):
                    pytest.fail(reason='Получили экран с онбордингом, а не блок с рекламой')
                else:
                    pytest.fail(reason='Не получили ни экран с онбордингом, ни блок с рекламой')

    @allure.step('Проверка отображения или отсутствия sticky рекламы')
    def is_sticky_presented(self):
        """Проверяем стики отображаются или нет"""
        sticky_elements = self.driver.find_elements(*StickyBannerLocators.STICKY_BANNER)
        return True if sticky_elements else False

    @allure.step('Считаем количество стик')
    def get_sticky_banners_count(self, expected_count, sticky_locator, time_to_wait=15):
        """
        Метод нужен для подсчета количества стики баннеров, которые отображаются на странице
        принимает локатор и ожидаемое количество стик,
        если стики меньше ожидаемого количества, то ждем окончания ретраев подбора (time_to_wait)
        метод возвращает не сами стики, а именно их количество
        """
        sticks = self.get_visible_elements(locator=sticky_locator, timeout=time_to_wait)
        sticks_count = len(sticks)
        if sticks_count < expected_count:
            time.sleep(time_to_wait)
            sticks = self.get_visible_elements(sticky_locator)
            sticks_count = len(sticks)
        return sticks_count

    @allure.step('Нажатие по кнопке "Подробнее об игре"')
    def click_more_info(self):
        self.element_invisible(TwinAppPageLocators.MORE_ABOUT_GAME_HIDDEN)
        self.wait_for_game_to_load()

        info_btn_locator = select_locator_middle_layer(
            self.driver, PlayhopGamePageLocators.MIDDLE_LAYER_INFO_BTN, TwinAppPageLocators.MORE_ABOUT_GAME
        )

        self.element_clickable(info_btn_locator).click()
        return AppPage(self.driver)

    @allure.step('Закрыть fullscreen рекламу при наличии')
    def close_fullscreen_adv_if_presented(self):
        expected_locator = (
            InterstitialLocators.FULLSCREEN_ADV_PCODE_CLOSE
            if self.driver.is_mobile
            else InterstitialLocators.MODAL_AD_CROSS_UNITED
        )
        try:
            self.element_clickable(expected_locator, 10).click()
        except TimeoutException:
            pass

    @allure.step('Проверка, что никакая interstitial реклама не отображается')
    def no_fullscreen_adv_is_displayed(self):
        google_ad_locator = InterstitialLocators.FULLSCREEN_PREBID_FRAME
        google_mock_locator = InterstitialLocators.FULLSCREEN_ADV_PLACEHOLDER

        with allure.step('Instream реклама не отображается'):
            self.wait_element_not_to_appear(GoogleInstreamLocators.ADV_CONTAINER, check_time=3)
        with allure.step('Prebid interstitial не отображается'):
            self.wait_element_not_to_appear(google_ad_locator, check_time=1)
            self.wait_element_not_to_appear(google_mock_locator, check_time=1)
        with allure.step('РСЯ interstitial не отображается'):
            visible_modal_window_with_fullscreen_adv = locator_compound_builder(
                locator=InterstitialLocators.MODAL_ADV,
                data_to_add=[InterstitialLocators.MODAL_ADV_IS_VISIBLE, InterstitialLocators.MODAL_ADV_FULLSCREEN],
            )
            self.wait_element_not_to_appear(visible_modal_window_with_fullscreen_adv, check_time=1)

    @allure.step('Проверяем, что нет sticky-рекламы ни РСЯ, ни Google, ни Promo')
    def check_no_sticky_is_displayed(self):
        self.element_invisible(StickyBannerLocators.STICKY_BANNER, timeout=10)
        self.element_invisible(StickyBannerLocators.STICKY_BANNER_YANDEX)
        self.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE)
        self.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED)
        self.element_invisible(StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL)

    @allure.step('Проверяем, что показывается promo sticky')
    def check_sticky_promo_is_displayed(self):
        self.get_visible_element(StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL, timeout=10)

    @allure.step('Проверяем, что нет кнопки отключения рекламы')
    def check_no_sticky_disable_adv_button(self):
        self.element_invisible(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)

    @allure.step('Получение ссылки на манифест')
    def get_game_manifest_url(self):
        return self.get_present_element(MainPageLocators.MANIFEST_LINK).get_attribute('href')

    @allure.step('Проверка высоты sticky баннера')
    def check_container_height_stcky(self, expected_heights):
        """Метод для проверки высоты стики-баннера"""
        sticky = self.get_visible_element(StickyBannerLocators.STICKY_BANNER)
        height_value = sticky.size['height']
        assert (
            height_value in expected_heights
        ), f'Ожидали, что высота стики будет одна из {expected_heights}px, фактическая высота стики {height_value}px'

    @allure.step('Открываем окно информации об игре из шапки')
    def open_info_from_header(self):
        self.element_clickable(GamePageLocators.HEADER_GAME_TITLE, timeout=10).click()

    @allure.step('Получаем данные рейтинга из гарда')
    def get_rating_from_guard(self) -> tuple[int, float]:
        locator = (
            GamePageLocators.GUARD_GAME_SCORE_VALUE_MOBILE
            if self.driver.is_mobile
            else GamePageLocators.GAME_SCORE_VALUE
        )
        score_value = int(self.get_visible_element(locator).text)
        rating_value = float(self.get_visible_element(GamePageLocators.GAME_RATING_VALUE).text.replace(',', '.'))
        return score_value, rating_value

    @allure.step('Проверяем отображение рейтинга в меню')
    def check_rating_in_menu(self) -> tuple[int, float]:
        score_value = self.get_visible_element(GamePageLocators.MENU_GAME_SCORE_VALUE).text
        score_text = self.get_visible_element(GamePageLocators.MENU_GAME_SCORE_TEXT).text
        rating_value = self.get_visible_element(GamePageLocators.MENU_GAME_RATING_VALUE).text
        rating_text = self.get_visible_element(GamePageLocators.MENU_GAME_RATING_TEXT).text
        data = get_rating_texts_data(self.driver)
        return check_rating_values(*data, score_value, score_text, rating_value, rating_text)

    @allure.step('Проверяем отображение рейтинга в окне информации из шапки игры')
    def check_rating_in_info(self) -> tuple[int, float]:
        if self.driver.is_mobile:
            score_value = self.get_visible_element(GamePageLocators.GUARD_GAME_SCORE_VALUE_MOBILE).text
            score_text = self.get_visible_element(GamePageLocators.GUARD_GAME_SCORE_TEXT_MOBILE).text
            rating_value = self.get_visible_element(GamePageLocators.GAME_RATING_VALUE).text
            rating_text = self.get_visible_element(GamePageLocators.INFO_GAME_RATING_TEXT_MOBILE).text
        else:
            score_value = self.get_visible_element(AppPageLocators.QUALITY_SCORE_VALUE).text
            score_text = self.get_visible_element(AppPageLocators.QUALITY_SCORE_TEXT).text
            rating_value = self.get_visible_element(AppPageLocators.RATING_VALUE).text
            rating_text = self.get_visible_element(AppPageLocators.RATING_TEXT).text
        data = get_rating_texts_data(self.driver)
        return check_rating_values(*data, score_value, score_text, rating_value, rating_text)

    @allure.step('Проверка значка с возрастом в гарде')
    def check_age_in_guard(self, expected_age, expected_color, color_name):
        self.guard_dialogue = GamePlayPopup(self.driver)
        age_tag_element = self.guard_dialogue.get_age_rating_element()
        check_age_tag_values(age_tag_element, expected_age, expected_color, color_name)

    @allure.step('Проверка названия сервиса в гарде')
    def check_rating_service_name_in_guard(self, expected_service_name):
        locator = GamePageLocators.GUARD_RATING_SERVICE_NAME
        service_name_tag_element = self.get_visible_element(locator)
        check_service_name_values(service_name_tag_element, expected_service_name)

    @allure.step('Проверка цвета рейтинга игры на сервисе в гарде')
    def check_rating_color_in_guard(self, expected_color, color_name):
        locator = GamePageLocators.GUARD_RATING_COLOR
        rating_color_tag_element = self.get_visible_element(locator)
        check_rating_color_values(rating_color_tag_element, expected_color, color_name)

    @allure.step('Проверка значка с возрастом в окне информации')
    def check_age_in_info(self, expected_age, expected_color, color_name):
        locator = GamePageLocators.AGE_TAG_INFO if not self.driver.is_mobile else GamePageLocators.AGE_TAG_MOBILE
        age_tag_element = self.get_visible_element(locator)
        check_age_tag_values(age_tag_element, expected_age, expected_color, color_name)

    def get_last_play_time_response(self, expected_request: str) -> int:
        response_body_list = get_response_body_list_by_url(self.driver, expected_request_url=expected_request)
        last_response = response_body_list[-1]
        play_time = last_response.get('play_time', None)  # ищем ключ 'play_time'
        assert isinstance(play_time, int), f'Значение play_time должно быть числом, получили: {play_time}'
        return play_time

    @allure.step('Проверяем наличие атрибута alt в картинках страницы игры с информацией')
    def check_for_empty_alt_app_page(self, game_title: str, lang: str = 'ru'):
        pairs = []

        img_elements = self.get_present_elements(AppPageLocators.GAME_IMAGE)
        img_elements += self.get_present_elements(AppPageLocators.MEDIA_INFO_IMG)
        if self.driver.is_mobile:
            img_elements += self.get_present_elements(AppPageLocators.GAME_IMAGE_SCROLLED)

        for img in img_elements:
            alt = img.get_attribute('alt')
            pairs.append((game_title, alt))

        # В русской локали к иконке игры добавляется слово "Игра" (первая или последняя в мобилах картинка img_elements)
        if lang == 'ru':
            if self.driver.is_mobile:
                pairs[-1] = (f'Игра {game_title}', pairs[-1][1])
            else:
                pairs[0] = (game_title, pairs[0][1])
        similar_cards = self.get_present_elements(SimilarGamesLocators.SIMILAR_GAMES_TILE)
        pairs += collect_title_alt_pairs(
            similar_cards, SimilarGamesLocators.SIMILAR_GAMES_TITLE, SimilarGamesLocators.SIMILAR_GAMES_IMG, page=self
        )

        assert_text_pairs(pairs)

    @allure.step('Получить ссылку из лого в гарде')
    def get_href_from_guard_logo(self):
        element = self.get_visible_element(GamePageLocators.GUARD_LOGO_LINK)
        return element.get_attribute('href')

    @allure.step('Получить ссылку из лого в шапке страницы')
    def get_href_from_header_logo(self):
        element = self.get_visible_element(GamePageLocators.HEADER_LOGO_LINK)
        return element.get_attribute('href')

    @allure.step('Получение модального окна покупки отключения рекламы')
    def get_buy_ads_modal(self):
        return self.get_visible_element(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG)

    @allure.step('Проверка диалога отключения рекламы')
    def check_disable_ads_popup(self):
        soft = SoftAsserts()
        if self.driver.is_mobile:
            disabling_ads_dialog = GamesMobileDisablingAdsDialog(self.driver)
            disabling_ads_dialog.soft_check_elements_on_disable_ads_dialog_mobile(soft_assert=soft)
        else:
            disabling_ads_dialog = GamesDisablingAdsDialog(self.driver)
            disabling_ads_dialog.soft_check_elements_on_disable_ads_dialog(soft_assert=soft)
        soft.assert_all()

    @allure.step('Закрытие диалога отключения рекламы')
    def close_disable_ads_popup(self):
        if self.driver.is_mobile:
            close_ads_dialog = GamesMobileDisablingAdsDialog(self.driver)
            close_ads_dialog.click_close_button_mobile()
        else:
            close_ads_dialog = GamesDisablingAdsDialog(self.driver)
            close_ads_dialog.click_close_button()

    @allure.step('Нажатие на элемент галереи номер {idx} в среднем слое')
    def middle_layer_click_gallery_item(self, idx: int = 1):
        items_list = self.get_present_elements(GamePageLocators.MIDDLE_LAYER_GALLERY_ITEM)
        items_list[idx].click()

    @allure.step('Нажатие по первой категории игры в среднем слое')
    def middle_layer_click_category_button(self):
        category_button = self.get_visible_element(GamePageLocators.MIDDLE_LAYER_GALLERY_CATEGORY_BUTTON)
        category_name = category_button.get_attribute('data-name')
        assert category_name, 'Название категории не должно быть пустым!'
        category_button.click()
        return category_name

    @allure.step('Переход на страницу разработчика из гарда')
    def open_developer_page_from_guard(self):
        """
        Метод открытия страницы разработчика. Важной особенностью является то, что открытие происходит в новой вкладке.
        Поэтому switch_to_window(1) - является обязательным. Если тест сломается на этом шаге, значит, убрали новую
        вкладку.
        """
        with allure.step('Клик по имени разработчика'):
            if self.driver.is_mobile or is_kubr_domain(self.driver):
                if is_kubr_domain(self.driver):
                    self.open_info_page()
                self.get_visible_element(AppPageLocators.DEVELOPER).click()
            else:
                self.find_element_and_click(GamePageLocators.MIDDLE_LAYER_DEVELOPER_NAME)
        self.switch_to_window(1)
        if self.driver.is_mobile:
            # В нашей мобильной эмуляции при переходе на новую вкладку рисуется десктопная верстка.
            # Для корректного отображения страницы делаем рефреш, после чего появляется корректная мобильная верстка.
            self.driver.refresh()

    @allure.step('Инициализация SDK на странице игры')
    def init_sdk_on_game_page(self):
        self.get_visible_element(GamePageElements.GAME_FRAME)
        self.execute_sdk_script('YaGames.init().then(ysdk => window.ysdk = ysdk)')

    @allure.step('Выполнение SDK скрипта на странице игры')
    def execute_sdk_script(self, script: str) -> None | Any:
        self.switch_to_frame(GamePageElements.GAME_FRAME)
        result = self.driver.execute_script(script)
        self.driver.switch_to.default_content()
        return result

    @allure.step('Нажатие на кнопку меню')
    def click_menu_button(self):
        """Clicks through lego-popup-hide-fixer"""
        header_menu_button = self.get_visible_element(GamePageLocators.HEADER_MENU)
        ActionChains(self.driver).move_to_element(header_menu_button).perform()  # для стабильности клика в меню
        return ActionChains(self.driver).move_to_element(header_menu_button).click().perform()

    @allure.step('Нажатие по балансу в шапке сайта')
    def click_header_balance(self):
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=20)
        balance_button = self.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY)
        balance_button.click()

    @allure.step('Открываем окно пополнения')
    def open_refill_window(self):
        if self.driver.is_mobile:
            self.click_menu_button()
            menu = GameMenuPopup(self.driver)
            menu.click_balance_button()
        else:
            self.click_header_balance()
        return BalanceModalElementGamePage(self.driver)

    @allure.step('Открытие окна пополнения')
    def open_balance_refill(self):
        if self.driver.is_mobile:
            self.click_menu_button()
            menu = GameMenuPopup(self.driver)
            menu.element_clickable(GamePageLocators.MENU_BALANCE_BTN).click()
        else:
            self.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY).click()

    @allure.step('Проверка, что счетчик портальной валюты не равен 0')
    def check_portal_currency_amount_not_zero(self, portal_currency_amount: int | str):
        if 'games-test' in self.driver.current_url or 'games-prestable' in self.driver.current_url:
            return  # Data deletes from testing every day
        if isinstance(portal_currency_amount, str):
            assert portal_currency_amount.isdigit(), 'Получили неверное значение баланса!'
            portal_currency_amount = int(portal_currency_amount.strip())
        assert portal_currency_amount != 0, 'Получили значение баланса "0" (ожидали значение не равное 0)'

    @allure.step('Клик на кнопку "Активировать код" в меню на странице игры')
    def click_promocodes_button_in_game_page_menu(self):
        promocode_button = self.get_visible_element(PromocodesLocators.PROMOCODES_ENTRY_POINT_GAME_PAGE)
        self.hover_element(promocode_button)  # для стабильности клика
        self.click_through_action(promocode_button)

    @allure.step('Проверка seo компонентов на странице игры')
    def soft_check_seo_components_game_page(self, soft_assert: SoftAsserts, lang):
        """Метод, для проверки seo компонентов софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(
                insert_data_into_locator(
                    HubTagPageLocators.TITLE_TAG,
                    TITLE_TAGS_GAME_PAGE_1212[self.driver.games_service][lang],
                )
            ),
            f'Не нашли текст {TITLE_TAGS_GAME_PAGE_1212[self.driver.games_service][lang]}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                insert_data_into_locator(
                    HubTagPageLocators.DESCRIPTION_SEO, SEO_DESCRIPTION_GAME_PAGE_1212[self.driver.games_service][lang]
                )
            ),
            f'Не нашли текст {SEO_DESCRIPTION_GAME_PAGE_1212[self.driver.games_service][lang]}',
        )

    @allure.step('Открываем попап с пополнением баланса')
    def open_balance_popup(self):
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=20)
        self.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY).click()
        return BalanceModalElementGamePage(self.driver)

    @allure.step('Проверка, что шапка на мобильных устройствах не отображается')
    def check_mobile_header_not_displayed(self):
        if self.driver.is_mobile:
            self.element_invisible(GamePageLocators.HEADER)

    def get_game_title_element(self):
        return self.get_visible_element(GamePageLocators.HEADER_GAME_TITLE)

    @allure.step('Получаем название игры')
    def get_header_game_title_text(self):
        return self.get_game_title_element().text

    @allure.step('Клик по кнопке отключения рекламы на странице игры')
    def click_disable_adv(self) -> DisablingAdsTariffsDialog:
        self.find_element_and_click(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)
        return DisablingAdsTariffsDialog(self.driver)

    @allure.step('Закрытие гарда нажатием по кнопке "играть"')
    def close_guard_dialogue(self):
        self.guard_dialogue = GamePlayPopup(self.driver)
        self.click_retry(self.guard_dialogue.play_button_locator)
        self.element_invisible(self.guard_dialogue.play_button_locator)
        # после среднего слоя иногда остается loading overlay игры, ждем его прогрузки
        self.element_invisible(GamePageLocators.SPLASHSCREEN_GAME_LOADING_TEXT, timeout=15)

    @allure.step('Нажимаем на логотип')
    def click_service_logo(self):
        self.element_clickable(self.service_button_locator).click()

    @allure.step('Открытие модалки описания игры')
    def open_info_page(self):
        if is_middle_layer(self.driver):
            self.click_menu_button()
            GameMenuPopup(self.driver).click_game_icon()
        elif self.driver.is_mobile:
            self.click_menu_button()
            menu = GameMenuPopup(self.driver)
            menu.click_game_icon()
            self.get_visible_elements(GamePageElements.APP_DRAWER)
        else:
            self.open_info_from_header()
            self.get_visible_elements(self.info_page_locator)
        return AppPage(self.driver)

    @allure.step('Нажимаем на кнопку фуллскрина')
    def click_fullscreen_button(self):
        self.find_element_and_click(GamePageLocators.HEADER_FULLSCREEN)

    @allure.step('Получаем значение текущего баланса')
    def get_amount_currency_balance(self):
        locator = (
            GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_VALUE
            if self.driver.is_mobile
            else ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_AMOUNT
        )
        if self.driver.is_mobile:
            self.open_refill_window()
        return self.get_visible_element(locator).text

    @allure.step('Нажимаем на GPP плашку')
    def click_gpp_button(self):
        gpp_popup = self.get_visible_element(PopupAdvLocators.GPP_POPUP, timeout=40)
        self.click_element_offset(gpp_popup, x_offset=25, y_offset=25)

    def wait_for_game_to_load(self, timeout=30):
        self.element_invisible(GamePageLocators.GAME_LOADER, timeout=timeout)

    @allure.step('Проверка, что открылась новая вкладка')
    def wait_new_tab_opened_with_expected_url(self, expected_url, timeout=15):
        self.number_of_windows_to_be(2)
        self.switch_to_window(1)
        self.wait_url_equal_expected(expected_url, timeout=timeout)


class GamePlayPopup:
    """Factory for GamePlayPopup"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopGamePlayPopup(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesGamePlayPopup(driver, *args, **kwargs)
        )


class CommonGamePlayPopup(BasePage):
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    def __init__(self, driver):
        super().__init__(driver)
        if driver.is_mobile:
            self.play_button_locator = GamePageLocators.PLAY_BUTTON_MOBILE
            assert self.is_element_present(
                self.play_button_locator, timeout=30
            ), f'Не нашли элемент с локатором {self.play_button_locator}'
        else:
            self.element_invisible(GamePageLocators.GAME_LOADER, timeout=30)
            self.play_button_locator = select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_PLAY_BUTTON, GamePageLocators.PLAY_BUTTON
            )
            guard_locator = select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_DIALOGUE, GamePageLocators.GUARD_DIALOGUE
            )
            assert self.is_element_present(guard_locator), f'Не нашли элемент с локатором {guard_locator}'

    @allure.step('Проверка ключевых элементов гарда')
    def soft_check_elements_on_game_play_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов гарда софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        if self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.PLAY_BUTTON_MOBILE, timeout=20),
                f'Не нашли кнопку "Играть" с локатором {GamePageLocators.PLAY_BUTTON_MOBILE}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.CANCEL_BUTTON_MOBILE),
                f'Не нашли кнопку "Назад" с локатором {GamePageLocators.CANCEL_BUTTON_MOBILE}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.GAME_TITLE_MOBILE),
                f'Не нашли название игры с локатором {GamePageLocators.GAME_TITLE_MOBILE}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.PLAY_BUTTON, timeout=20),
                f'Не нашли кнопку "Играть" с локатором {GamePageLocators.PLAY_BUTTON}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.CANCEL_BUTTON),
                f'Не нашли кнопку "Отмена" с локатором {GamePageLocators.CANCEL_BUTTON}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePageLocators.GAME_TITLE),
                f'Не нашли название игры с локатором {GamePageLocators.GAME_TITLE}',
            )

    @allure.step('Нажимаем на лого сервиса')
    def click_service_logo_btn(self):
        locator = GamePageLocators.SERVICE_LOGO_MOBILE if self.driver.is_mobile else GamePageLocators.GUARD_LOGO_LINK
        self.find_element_and_click(locator)

    @allure.step('Кликаем кнопку "Назад/Отмена" в гарде')
    def click_cancel_button(self):
        locator = (
            GamePageLocators.CANCEL_BUTTON_MOBILE
            if self.driver.is_mobile
            else select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_BACK_BUTTON, GamePageLocators.CANCEL_BUTTON
            )
        )
        self.element_clickable(locator, timeout=7).click()

    @allure.step('Получаем элемент кнопки "Играть"')
    def get_play_button_element(self):
        return self.get_visible_element(self.play_button_locator)

    @allure.step('Получаем название игры')
    def get_game_title_text(self):
        locator = (
            GamePageLocators.GAME_TITLE_MOBILE
            if self.driver.is_mobile
            else select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_GAME_TITLE, GamePageLocators.GAME_TITLE
            )
        )
        return self.get_visible_element(locator).text

    @crop_screenshot((10, 20, 340, 330))
    def screenshot(self, name):
        super().screenshot(name)

    @allure.step('Проверяем основные элементы в гарде')
    def check_guard_elements(self):
        if self.driver.is_mobile:
            with allure.step('Проверяем наличие лого'):
                self.get_visible_element(GamePageLocators.SERVICE_LOGO_MOBILE)
            with allure.step('Проверяем возрастное ограничение'):
                self.get_visible_element(GamePageLocators.AGE_RATING_MOBILE)
            with allure.step('Проверяем разработчика'):
                self.get_visible_element(GamePageLocators.PUBLISHER_MOBILE)
        else:
            if is_middle_layer(self.driver):
                age_rating_locator = GamePageLocators.MIDDLE_LAYER_AGE_RATING
                publisher_locator = GamePageLocators.MIDDLE_LAYER_PUBLISHER
                game_score_container_locator = GamePageLocators.MIDDLE_LAYER_RATINGS_CONTAINER
            else:
                logo_locator = GamePageLocators.SERVICE_LOGO
                age_rating_locator = GamePageLocators.AGE_TAG_GUARD
                publisher_locator = GamePageLocators.PUBLISHER
                game_score_container_locator = GamePageLocators.GUARD_GAME_SCORE
                with allure.step('Проверяем наличие лого'):
                    self.get_visible_element(logo_locator)
            with allure.step('Проверяем возрастное ограничение'):
                self.get_visible_element(age_rating_locator)
            with allure.step('Проверяем разработчика'):
                self.get_visible_element(publisher_locator)
            with allure.step('Проверяем область рейтинга и игроков'):
                container = self.get_visible_element(game_score_container_locator)
                self.get_visible_element(GamePageLocators.PLAYERS_RATING, parent_element=container)
                self.get_visible_element(GamePageLocators.GAME_SCORE_ROW, parent_element=container)

    @allure.step('Проверяем новый рейтинг')
    def check_new_rating(self):
        if self.driver.is_mobile:
            self.get_visible_element(GamePageLocators.GAME_SCORE_VALUE)
        else:
            self.get_visible_element(GamePageLocators.PLAYERS_RATING)

    @allure.step('Свайп до страницы инструкций в гарде')
    def swipe_curtain(self):
        self.driver.execute_script("document.querySelector('.game-page__instruction').scrollIntoView()")

    @allure.step('Свайп до блока с кнопками "Поделиться" и "Сообщить о проблеме" в гарде')
    def swipe_to_ugc(self):
        self.driver.execute_script("document.querySelector('.game-page__share-and-support').scrollIntoView()")

    @allure.step('Свайп к элементу {locator}')
    def swipe_to_(self, locator):
        self.driver.execute_script(f"document.querySelector('.{locator[1]}').scrollIntoView()")

    @allure.step('Получение имени разработчика из гарда')
    def get_publisher_name(self):
        locator = (
            GamePageLocators.PUBLISHER_MOBILE
            if self.driver.is_mobile
            else select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_PUBLISHER, GamePageLocators.PUBLISHER
            )
        )
        return self.get_visible_element(locator).text

    @allure.step('Получение кнопки авторизации в гарде')
    def get_guard_authorization_button(self) -> WebElement:
        login_control_locator = (
            GamePageLocators.AUTHORIZATION_PERMISSION_GROUP
            if self.driver.is_mobile
            else GamePageLocators.AUTHORIZATION_CONTROL
        )
        button_locator = (
            GamePageLocators.AUTHORIZATION_BUTTON_GENERAL
            if self.driver.is_mobile
            else GamePageLocators.AUTHORIZATION_BUTTON_GENERAL_
        )

        login_control = self.get_visible_element(login_control_locator)
        return self.element_clickable(button_locator, parent_element=login_control)

    def get_age_rating_element(self):
        locator = (
            GamePageLocators.AGE_TAG_MOBILE
            if self.driver.is_mobile
            else select_locator_middle_layer(
                self.driver, GamePageLocators.MIDDLE_LAYER_AGE_RATING, GamePageLocators.AGE_TAG_GUARD
            )
        )
        return self.get_visible_element(locator)


class GameMenuPopup:
    """Factory for GameMenuPopup"""

    def __new__(cls, driver):
        return PlayhopGameMenuPopup(driver) if getattr(driver, 'is_int_service', False) else GamesGameMenuPopup(driver)


class SimilarGames:
    """Factory for SimilarGames"""

    def __new__(cls, driver):
        return PlayhopSimilarGames(driver) if getattr(driver, 'is_int_service', False) else GamesSimilarGames(driver)


class GamesGamePage(CommonGamePage):
    def __init__(self, driver):
        super().__init__(driver)

        self.game_frame = self.get_present_element(GamePageElements.GAME_FRAME)

        self.service_button_locator = GamePageLocators.HEADER_SERVICE_LOGO

    @allure.step('Проверка элементов страницы игры софт-ассертами')
    def soft_check_common_elements_on_game_page(self, soft_assert: SoftAsserts, distrib_page=False):
        """Метод, для проверки ключевых элементов страницы игры софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_visible(GamePageLocators.HEADER),
            f'Не нашли шапку игры с локатором {GamePageLocators.HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_visible(GamePageLocators.HEADER_MENU),
            f'Не нашли кнопку меню с локатором {GamePageLocators.HEADER_MENU}',
        )
        if not self.driver.is_mobile and not is_middle_layer(self.driver):
            soft_assert.assert_true(
                self.is_element_visible(GamePageLocators.HEADER_GAME_TITLE),
                f'Не нашли название игры с локатором {GamePageLocators.HEADER_GAME_TITLE}',
            )
        if not distrib_page:
            soft_assert.assert_true(
                self.is_element_visible(GamePageLocators.HEADER_FULLSCREEN),
                f'Не нашли кнопку фуллскрина с локатором {GamePageLocators.HEADER_FULLSCREEN}',
            )

    @allure.step('Проверка наличия кнопки отключения рекламы')
    def soft_check_disable_ad_button_on_game_page(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.HEADER_DISABLE_ADV_BUTTON),
            f'Не нашли в шапке кнопку "Отключить рекламу" с локатором {GamePageLocators.HEADER_DISABLE_ADV_BUTTON}',
        )

    @allure.step('Нажимаем на название игры')
    def click_header_game_title_button(self):
        self.get_game_title_element().click()

    @allure.step('Нажатие на кнопку вызова друзьям')
    def challenge_friends_from_play_menu(self):
        challenge_button = self.get_visible_element(GamePageLocators.MENU_CHALLENGE_FRIENDS)
        challenge_button.click()

    @allure.step('Проверка элементов лидерборда')
    def leaderboard_elements_ex(self):
        self.get_visible_element(AppPageLocators.LEADERBOARD)
        leaderboard_title = self.get_visible_element(AppPageLocators.LEADERBOARD_TITLE)
        assert leaderboard_title.text != '', 'Отсутствует текст "Лучшие игроки" в заголовке лидерборда'
        if not self.driver.find_elements(*AppPageLocators.LEADERBOARD_TABLE):
            play_button = self.get_visible_element(AppPageLocators.LEADERBOARD_PLAY_BUTTON_INGAME)
            empty_leaderboard = self.get_visible_element(AppPageLocators.LEADERBOARD_EMPTY)
            assert play_button.text != '', 'Отсутствует текст "Играть" у кнопки'
            assert (
                empty_leaderboard.text != ''
            ), 'Отсутствует текст "Ещё никто не поставил в этой игре рекорд. Станьте первым!" в лидерборде'

    @allure.step('Переход к покупке внутриигровой ценности в игре "1212!"')
    @retry(tries=2)
    def click_buy_block_1212(self):
        self.switch_to_frame(GamePageElements.GAME_FRAME)
        ls = LocalStorage(self.driver)
        ls.set('isGameOver', 'true')
        self.driver.refresh()
        self.wait_for_game_to_load()
        self.check_app_context(ExternalElementsLocators.BUY_BUTTON_1212)
        self.element_clickable(PlayhopExternalElementsLocators.BUY_BUTTON_1212)
        self.click_retry(PlayhopExternalElementsLocators.BUY_BUTTON_1212)
        self.driver.switch_to.default_content()

    @allure.step('Подготовка настроек гарда через API')
    def prepare_guard_setting_on_server(self, config, game_id, lang='ru'):
        cookies = get_auth_cookies(self.driver)
        helper = APIHelper(config)
        helper.post_sdk_v1_player_private_info(cookies, game_id, lang=lang)
        # Для сохранения изменений, необходимо перезагрузить страницу.
        # При обычном driver.refresh() не сохраняются query-параметры, поэтому код написан через driver.get.
        self.driver.get(config.start_url(lang=lang, game_id=game_id))

    @allure.step('Проверка баланса в шапке сайта')
    def check_header_balance(self):
        self.get_visible_element(GamePageLocators.HEADER_BALANCE, timeout=15)
        if not self.driver.is_mobile:
            self.element_invisible(GamePagePurchaseModalLocators.PURCHASE_POPUP_BALANCE_SPINNER, timeout=30)
            balance_value = self.get_visible_element(GamePagePurchaseModalLocators.PURCHASE_POPUP_CURRENT_BALANCE_VALUE)
            assert balance_value.text != '', 'В хедере нет баланса'

    @allure.step('Проигрыш и покупка блока в "1212!"')
    def losing_and_buying_1212(self):
        """Метод для проигрыша и покупки блока в игре 1212 с закрытием модального окна об успешной оплате"""

        with allure.step('Проигрываем и покупаем блок'):
            self.click_buy_block_1212()
            buy_dialogue = InAppDialogue(self.driver)
            buy_dialogue.click_buy()
        with allure.step('Закрываем успешное окно и ждем исчезновения'):
            buy_dialogue.check_successful_dialogue_is_visible()
            buy_dialogue.click_back_to_game_btn()


class GamesGamePlayPopup(CommonGamePlayPopup):

    def get_popup_element(self):
        locator = GamePageLocators.MOBILE_GUARD_DIALOGUE if self.driver.is_mobile else GamePageLocators.GUARD_DIALOGUE
        return self.get_visible_element(locator, timeout=30)

    @allure.step('Свайп до блока приглашения друзей и лидерборда')
    @retry(exceptions=JavascriptException, tries=20, delay=0.1)
    def swipe_to_invite_friends_lb_block(self):
        self.driver.execute_script("document.querySelector('.leaderboard__title').scrollIntoView()")

    @allure.step('Нажатие по кнопке логина в блоке лидерборда')
    @retry(exceptions=(JavascriptException, TimeoutException), tries=20, delay=0.1)
    def click_lb_login_button(self):
        self.driver.execute_script("document.querySelector('.game-page__share-and-support').scrollIntoView()")
        self.driver.execute_script("document.querySelector('.leaderboard__header').scrollIntoView()")
        self.element_clickable(AppPageLocators.LEADERBOARD_LOGIN_BUTTON).click()

    @allure.step('Клик по кнопке авторизации в гарде')
    def click_guard_authorization_button(self):
        login_button = self.get_guard_authorization_button()
        login_button.click()


class CommonGameMenuPopup(BasePage):

    def check_rate_game_button_in_menu(self, lang='ru'):
        if lang == 'ru':
            with allure.step('Проверка отображения кнопки "Оценить игру"'):
                self.get_visible_element(GamePageLocators.MENU_RATE_GAME)
        else:
            with allure.step('Проверка отсутствия кнопки "Оценить игру"'):
                self.element_invisible(GamePageLocators.MENU_RATE_GAME)


class GamesGameMenuPopup(CommonGameMenuPopup):
    locator = GamePageLocators.GAME_MENU_REACT

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        if self.driver.is_mobile:
            assert self.is_element_present(
                GamePageLocators.MOBILE_GAME_MENU_POPUP
            ), f'Не нашли элемент с локатором {GamePageLocators.MOBILE_GAME_MENU_POPUP}'
            #  Нужно, для проверки завершения анимации показа попапа
            self.get_visible_element(GamePageLocators.MENU_MOBILE_ALREADY_OPENED, 6)
        else:
            assert self.is_element_present(
                GamePageLocators.GAME_MENU_REACT
            ), f'Не нашли элемент с локатором {GamePageLocators.GAME_MENU_REACT}'
        self.get_visible_element(GamePageLocators.MENU_OPEN_CATALOGUE)

        self.menu_new_game_data_locator = GamePageLocators.MENU_NEW_GAME_DATA
        self.menu_new_users_rating_locator = GamePageLocators.MENU_NEW_USERS_GAME_RATING
        self.menu_new_game_high_score_locator = GamePageLocators.MENU_NEW_GAME_HIGH_SCORE
        self.menu_new_game_standard_score_locator = GamePageLocators.MENU_NEW_GAME_STANDARD_SCORE
        self.pop_up_overlay_locator = (
            GamePageLocators.MENU_POP_UP_OVERLAY
            if not driver.is_mobile
            else GamePageLocators.MENU_POP_UP_OVERLAY_MOBILE
        )

    @allure.step('Проверка ключевых элементов меню в игре')
    def soft_check_elements_on_game_menu_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов меню в игре софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_SINGLE_LOGO),
            f'Не нашли лого "Яндекс игры" с локатором {GamePageLocators.MENU_SINGLE_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_OPEN_CATALOGUE),
            f'Не нашли кнопку "Открыть каталог" с локатором {GamePageLocators.MENU_OPEN_CATALOGUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_GAME_DESCRIPTION),
            f'Не нашли блок описания с локатором {GamePageLocators.MENU_GAME_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_GAME_ICON),
            f'Не нашли иконку игры с локатором {GamePageLocators.MENU_GAME_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_GAME_TITLE),
            f'Не нашли название игры с локатором {GamePageLocators.MENU_GAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_SHARE_GAME),
            f'Не нашли кнопку "Поделиться" с локатором {GamePageLocators.MENU_SHARE_GAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_CLAIM),
            f'Не нашли кнопку "Сообщить о проблеме" с локатором {GamePageLocators.MENU_CLAIM}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_CHALLENGE_FRIENDS),
            f'Не нашли кнопку "Вызов друзьям" с локатором {GamePageLocators.MENU_CHALLENGE_FRIENDS}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_DISABLE_AD),
            f'Не нашли кнопку "Отключить рекламу" с локатором {GamePageLocators.MENU_DISABLE_AD}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_HOW_TO_PLAY),
            f'Не нашли кнопку "Как играть" с локатором {GamePageLocators.MENU_HOW_TO_PLAY}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.MENU_ADD_SHORTCUT, 5),
            f'Не нашли кнопку "Добавить на рабочий стол" с локатором {GamePageLocators.MENU_ADD_SHORTCUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(self.pop_up_overlay_locator),
            f'Не нашли оверлей с локатором {self.pop_up_overlay_locator}',
        )

    @allure.step('Получаем название игры')
    def get_title_text(self):
        return self.get_visible_element(GamePageLocators.MENU_GAME_TITLE).text

    @allure.step('Кликаем на иконку игры')
    def click_game_icon(self):
        self.click_through(self.get_visible_element(GamePageLocators.MENU_GAME_ICON))

    @allure.step('Кликаем на "Оценить игру" игры')
    def click_rate_game(self):
        self.element_clickable(GamePageLocators.MENU_RATE_GAME).click()

    @allure.step('Кликаем в кнопку "Баланс"')
    def click_balance_button(self):
        self.element_clickable(GamePageLocators.MENU_BALANCE_BTN).click()

    @allure.step('Кликаем на "Поделиться"')
    def click_share_game(self):
        self.element_clickable(GamePageLocators.MENU_SHARE_GAME).click()

    @allure.step('Кликаем на "Добавить на рабочий стол"')
    def click_add_shortcut(self):
        self.element_clickable(GamePageLocators.MENU_ADD_SHORTCUT, 5).click()

    @allure.step('Нажимаем кнопку "Открыть каталог"')
    def click_open_catalogue_button(self):
        self.element_clickable(GamePageLocators.MENU_OPEN_CATALOGUE, 6).click()

    @allure.step('Нажимаем кнопку "Сообщить о проблеме"')
    def click_claim_button(self):
        self.element_clickable(GamePageLocators.MENU_CLAIM).click()

    @allure.step('Нажимаем кнопку "Отключить рекламу"')
    def click_disable_ad_button(self):
        self.element_clickable(GamePageLocators.MENU_DISABLE_AD, 6).click()

    @allure.step('Получаем блок с информацией об игре')
    def get_menu_game_data(self):
        return self.get_visible_element(GamePageLocators.MENU_GAME_DATA)

    @allure.step('Нажимаем на оверлей')
    def click_game_menu_overlay(self):
        self.element_clickable(self.pop_up_overlay_locator).click()

    @allure.step('Нажимаем на кнопку "Вызов друзьям"')
    def click_leaderboard(self):
        self.element_clickable(GamePageLocators.MENU_CHALLENGE_FRIENDS).click()

    @allure.step('Нажимаем на кнопку "Как играть"')
    def click_how_to_play(self):
        self.element_clickable(GamePageLocators.MENU_HOW_TO_PLAY).click()

    def get_menu_rows(self):
        return [x for x in self.get_visible_elements(GamePageLocators.MENU_ROW) if x.get_attribute('id')]

    @allure.step('Проверяем наличие атрибута alt в меню игры')
    def check_for_empty_alt_game_menu(self):
        game_menu_img_alt = self.get_visible_element(GamePageLocators.MENU_GAME_ICON).get_attribute('alt')
        title = self.get_visible_element(GamePageLocators.MENU_GAME_TITLE).get_attribute('textContent')
        pair = (title, game_menu_img_alt)
        assert_text_pairs([pair])


class GamesDisablingAdsDialog(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG
        ), f'Не нашли элемент с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG}'

        self.driver.switch_to.default_content()

    @allure.step('Проверка ключевых элементов окна отключения рекламы на десктопе')
    def soft_check_elements_on_disable_ads_dialog(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов окна отключения рекламы софт-ассертами на десктопе.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ICON),
            f'Не нашли иконку отключения рекламы с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HEADER),
            f'Не нашли заголовок "Отключение рекламы на 24 часа" с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_WRAPPER),
            f'Не нашли блок с ценой с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_WRAPPER}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_PRICE),
            f'Не нашли цену за сколько покупаем с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_PRICE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_YAN_ICON),
            f'Не нашли значок валюты у цены с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_YAN_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_DESCRIPTION),
            f'Не нашли описание где отключается реклама с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE),
            f'Не нашли текущий баланс с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK),
            f'Не нашли текст "Для совершения покупки необходимо авторизоваться" с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON),
            f'Не нашли кнопку "Авторизоваться" с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION),
            f'Не нашли текст "Вход с логином надежно сохранит прогресс.." с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON),
            f'Не нашли кнопку "Войти" с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON),
            f'Не нашли крестик закрытия с локатором {GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON}',
        )

    @allure.step('Нажимаем на крестик')
    def click_close_button(self):
        self.element_clickable(GamePageDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON).click()

    @allure.step('Скрываем блок выбора способы оплаты')
    def hide_payment_methods_block(self):
        self.click_through(
            self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT)
        )

    @allure.step('Скрываем тултип в окне отключения рекламы')
    def hide_onboarding_tooltip(self):
        self.hide_element_from_page(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)

    @allure.step('Дожидаемся появления тултипа в окне отключения рекламы')
    def wait_tooltip_appear(self):
        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP, 10)


class GamesSimilarGames(BasePage):
    locator = SimilarGamesLocators.SIMILAR_GAMES_AREA

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        self.similar_games_area = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_AREA, 15)
        self.all_games_stub = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_ALL_GAMES_BUTTON)
        self.close_button = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)

    @allure.step('Получение списка похожих игр')
    def get_tiles_list(self):
        tiles_list = []
        for i in self.driver.find_elements(*SimilarGamesLocators.SIMILAR_GAMES_TILE):
            tiles_list.append(i)
        return tiles_list


class PlayhopGamePage(CommonGamePage):
    """Game page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)
        self.game_frame = self.get_present_element(GamePageElements.GAME_FRAME)
        self.check_app_context(PlayhopGamePageLocators.HEADER)

        self.service_button_locator = PlayhopGamePageLocators.HEADER_SERVICE_LOGO

    @allure.step('Проверка элементов страницы игры софт-ассертами')
    def soft_check_common_elements_on_game_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы игры софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_visible(PlayhopGamePageLocators.HEADER),
            f'Не нашли шапку игры с локатором {PlayhopGamePageLocators.HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_visible(PlayhopGamePageLocators.HEADER_MENU),
            f'Не нашли кнопку меню с локатором {PlayhopGamePageLocators.HEADER_MENU}',
        )
        if not self.driver.is_mobile and not is_middle_layer(self.driver):
            soft_assert.assert_true(
                self.is_element_visible(PlayhopGamePageLocators.HEADER_GAME_TITLE),
                f'Не нашли название игры с локатором {PlayhopGamePageLocators.HEADER_GAME_TITLE}',
            )
        soft_assert.assert_true(
            self.is_element_visible(PlayhopGamePageLocators.HEADER_FULLSCREEN),
            f'Не нашли кнопку фуллскрина с локатором {PlayhopGamePageLocators.HEADER_FULLSCREEN}',
        )

    @allure.step('Нажимаем на название игры')
    def click_header_game_title_button(self):
        self.get_game_title_element().click()

    @allure.step('Нажатие на кнопку вызова друзьям')
    def challenge_friends_from_play_menu(self):
        challenge_button = self.get_visible_element(PlayhopGamePageLocators.MENU_CHALLENGE_FRIENDS)
        challenge_button.click()

    @allure.step('Проверка элементов лидерборда')
    def leaderboard_elements_ex(self):
        self.get_visible_element(AppPageLocators.LEADERBOARD)
        leaderboard_title = self.get_visible_element(AppPageLocators.LEADERBOARD_TITLE)
        assert leaderboard_title.text != '', 'Отсутствует текст "Лучшие игроки" в заголовке лидерборда'
        if not self.driver.find_elements(*AppPageLocators.LEADERBOARD_TABLE):
            play_button = self.get_visible_element(AppPageLocators.LEADERBOARD_PLAY_BUTTON_INGAME)
            empty_leaderboard = self.get_visible_element(AppPageLocators.LEADERBOARD_EMPTY)
            assert play_button.text != '', 'Отсутствует текст "Играть" у кнопки'
            assert (
                empty_leaderboard.text != ''
            ), 'Отсутствует текст "Ещё никто не поставил в этой игре рекорд. Станьте первым!" в лидерборде'

    @allure.step('Переход к покупке внутриигровой ценности в игре "1212!"')
    @retry(tries=2)
    def click_buy_block_1212(self):
        self.switch_to_frame(GamePageElements.GAME_FRAME)
        ls = LocalStorage(self.driver)
        ls.set('isGameOver', 'true')
        self.driver.refresh()
        self.wait_for_game_to_load()
        self.check_app_context(PlayhopExternalElementsLocators.BUY_BUTTON_1212)
        self.element_clickable(PlayhopExternalElementsLocators.BUY_BUTTON_1212)
        self.click_retry(PlayhopExternalElementsLocators.BUY_BUTTON_1212)
        self.driver.switch_to.default_content()

    @allure.step('Проверка баланса в шапке сайта')
    def check_header_balance(self):
        self.get_visible_element(PlayhopGamePageLocators.HEADER_BALANCE, timeout=15)
        if not self.driver.is_mobile:
            self.element_invisible(GamePagePurchaseModalLocators.PURCHASE_POPUP_BALANCE_SPINNER, timeout=30)
            balance_value = self.get_visible_element(GamePagePurchaseModalLocators.PURCHASE_POPUP_CURRENT_BALANCE_VALUE)
            assert balance_value.text != '', 'В хедере нет баланса'

    @allure.step('Подготовка настроек гарда через API')
    def prepare_guard_setting_on_server(self, config, game_id, lang='en'):
        cookies = get_auth_cookies(self.driver, is_international_service=True)
        helper = APIHelper(config)
        helper.post_sdk_v1_player_private_info(cookies, game_id, lang=lang)
        # Для сохранения изменений, необходимо перезагрузить страницу.
        # При обычном driver.refresh() не сохраняются query-параметры, поэтому код написан через driver.get.
        self.driver.get(config.start_url(lang=lang, game_id=game_id))


class PlayhopGamePlayPopup(CommonGamePlayPopup):

    def get_popup_element(self):
        if self.driver.is_mobile:
            guard_locator = PlayhopGamePageLocators.MOBILE_GUARD_DIALOGUE
        else:
            guard_locator = select_locator_middle_layer(
                self.driver, PlayhopGamePageLocators.MIDDLE_LAYER_DIALOGUE, GamePageLocators.GUARD_DIALOGUE
            )
        return self.get_visible_element(guard_locator, timeout=30)

    @allure.step('Клик по кнопке авторизации в гарде')
    def click_guard_authorization_button(self) -> None:
        login_button = self.get_guard_authorization_button()
        login_button.click()


class PlayhopGameMenuPopup(CommonGameMenuPopup):
    locator = PlayhopGamePageLocators.GAME_MENU

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        if self.driver.is_mobile:
            assert self.is_element_present(
                PlayhopGamePageLocators.MOBILE_GAME_MENU_POPUP
            ), f'Не нашли элемент с локатором {PlayhopGamePageLocators.MOBILE_GAME_MENU_POPUP}'

            #  Нужно, для проверки завершения анимации показа попапа
            self.get_visible_element(PlayhopGamePageLocators.MENU_MOBILE_ALREADY_OPENED, 6)
        else:
            assert self.is_element_present(
                PlayhopGamePageLocators.GAME_MENU
            ), f'Не нашли элемент с локатором {PlayhopGamePageLocators.GAME_MENU}'
        self.get_visible_element(GamePageLocators.MENU_OPEN_CATALOGUE)

        self.menu_new_game_data_locator = PlayhopGamePageLocators.MENU_NEW_GAME_DATA
        self.menu_new_users_rating_locator = PlayhopGamePageLocators.MENU_NEW_USERS_GAME_RATING
        self.menu_new_game_high_score_locator = GamePageLocators.MENU_NEW_GAME_HIGH_SCORE
        self.menu_new_game_standard_score_locator = GamePageLocators.MENU_NEW_GAME_STANDARD_SCORE
        self.pop_up_overlay_locator = (
            GamePageLocators.MENU_POP_UP_OVERLAY
            if not driver.is_mobile
            else GamePageLocators.MENU_POP_UP_OVERLAY_MOBILE
        )

    @allure.step('Проверка ключевых элементов меню в игре')
    def soft_check_elements_on_game_menu_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов меню в игре софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_YANDEX_LOGO),
            f'Не нашли лого с локатором {PlayhopGamePageLocators.MENU_YANDEX_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_OPEN_CATALOGUE),
            f'Не нашли кнопку "Открыть каталог" с локатором {PlayhopGamePageLocators.MENU_OPEN_CATALOGUE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_GAME_DESCRIPTION),
            f'Не нашли блок с описанием игры с локатором {PlayhopGamePageLocators.MENU_GAME_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_GAME_ICON),
            f'Не нашли иконку игры с локатором {PlayhopGamePageLocators.MENU_GAME_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_GAME_TITLE),
            f'Не нашли название игры с локатором {PlayhopGamePageLocators.MENU_GAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_SHARE_GAME),
            f'Не нашли кнопку "Поделиться" с локатором {PlayhopGamePageLocators.MENU_SHARE_GAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_CLAIM),
            f'Не нашли кнопку "Сообщить о проблеме" с локатором {PlayhopGamePageLocators.MENU_CLAIM}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_DISABLE_AD),
            f'Не нашли кнопку "Отключить рекламу" с локатором {PlayhopGamePageLocators.MENU_DISABLE_AD}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_HOW_TO_PLAY),
            f'Не нашли кнопку "Как играть" с локатором {PlayhopGamePageLocators.MENU_HOW_TO_PLAY}',
        )
        soft_assert.assert_true(
            self.is_element_present(self.pop_up_overlay_locator),
            f'Не нашли оверлей с локатором {self.pop_up_overlay_locator}',
        )
        soft_assert.assert_true(
            self.is_element_present(PlayhopGamePageLocators.MENU_ADD_SHORTCUT, 5),
            f'Не нашли кнопку "Добавить на рабочий стол" с локатором {PlayhopGamePageLocators.MENU_ADD_SHORTCUT}',
        )

    @allure.step('Получаем название игры')
    def get_title_text(self):
        return self.get_visible_element(PlayhopGamePageLocators.MENU_GAME_TITLE).text

    @allure.step('Кликаем на иконку игры')
    def click_game_icon(self):
        self.click_through(self.get_visible_element(PlayhopGamePageLocators.MENU_GAME_ICON))

    @allure.step('Кликаем на "Поделиться"')
    def click_share_game(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_SHARE_GAME).click()

    @allure.step('Кликаем в кнопку "Баланс"')
    def click_balance_button(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_BALANCE_BTN).click()

    @allure.step('Кликаем на "Добавить на рабочий стол"')
    def click_add_shortcut(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_ADD_SHORTCUT, 5).click()

    @allure.step('Нажимаем кнопку "Открыть каталог"')
    def click_open_catalogue_button(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_OPEN_CATALOGUE, 6).click()

    @allure.step('Нажимаем кнопку "Сообщить о проблеме"')
    def click_claim_button(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_CLAIM).click()

    @allure.step('Нажимаем кнопку "Отключить рекламу"')
    def click_disable_ad_button(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_DISABLE_AD, 6).click()

    @allure.step('Получаем блок с информацией об игре')
    def get_menu_game_data(self):
        return self.get_visible_element(PlayhopGamePageLocators.MENU_GAME_DATA)

    @allure.step('Нажимаем на оверлей')
    def click_game_menu_overlay(self):
        self.element_clickable(self.pop_up_overlay_locator).click()

    @allure.step('Нажимаем на кнопку "Как играть"')
    def click_how_to_play(self):
        self.element_clickable(PlayhopGamePageLocators.MENU_HOW_TO_PLAY).click()

    def get_menu_rows(self):
        return [x for x in self.get_visible_elements(PlayhopGamePageLocators.MENU_ROW) if x.get_attribute('id')]

    @allure.step('Проверяем наличие атрибута alt в меню игры')
    def check_for_empty_alt_game_menu(self):
        game_menu_img_alt = self.get_visible_element(GamePageLocators.MENU_GAME_ICON).get_attribute('alt')
        title = self.get_visible_element(GamePageLocators.MENU_GAME_TITLE).get_attribute('textContent')
        pair = (title, game_menu_img_alt)
        assert_text_pairs([pair])


class PlayhopSimilarGames(BasePage):
    locator = SimilarGamesLocators.SIMILAR_GAMES_AREA

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        self.similar_games_area = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_AREA, 15)
        self.all_games_stub = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_ALL_GAMES_BUTTON)
        self.close_button = self.get_visible_element(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)

    @allure.step('Получение списка похожих игр')
    def get_tiles_list(self):
        tiles_list = []
        for i in self.driver.find_elements(*SimilarGamesLocators.SIMILAR_GAMES_TILE):
            tiles_list.append(i)
        return tiles_list
