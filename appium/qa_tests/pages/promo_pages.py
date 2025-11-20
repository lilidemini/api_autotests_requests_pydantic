import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.url_builder import ServiceURLBuilder
from pages.catalogue.catalogue_pages import CommonCataloguePage
from locators.catalogue_page_locators import CataloguePageLocators
from locators.promo_locators import PromosPageLocators, PromoOnboardingLocators
from pages.base_pages import BasePage


class PromosPage(CommonCataloguePage):
    """Catalogue page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)
        locator = (
            CataloguePageLocators.TOUCH_MAIN_SECTION if driver.is_mobile else CataloguePageLocators.DESKTOP_MAIN_SECTION
        )
        assert self.is_element_present(locator, 10), f'Не нашли элемент с локатором {locator}'

    @allure.step('Проверка ключевых элементов страницы "Промо"')
    def soft_check_elements_on_promo_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы Промо софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(CataloguePageLocators.FEED_SECTION_NAME_WOUT_H2),
                f'Не нашли название категории "Скидкии и акции" с локатором {CataloguePageLocators.FEED_SECTION_NAME_WOUT_H2}',
            )
        soft_assert.assert_true(
            self.are_elements_visible(PromosPageLocators.PROMO_CARD),
            f'Не нашли карточки промо с локатором {PromosPageLocators.PROMO_CARD}',
        )

    @allure.step('Проверка ключевых элементов карточки игры в разделе "Промо"')
    def soft_check_elements_on_promo_card(self, soft_assert: SoftAsserts, promo_card_element=None):
        """Метод, для проверки ключевых элементов в карточке промо.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_IMAGE, parent_element=promo_card_element),
            f'Не нашли картинку с локатором {PromosPageLocators.PROMO_CARD_IMAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_CONTENT, parent_element=promo_card_element),
            f'Не нашли блок с контентом с локатором {PromosPageLocators.PROMO_CARD_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_PROMO_TITLE, parent_element=promo_card_element),
            f'Не нашли заголовок с локатором {PromosPageLocators.PROMO_CARD_PROMO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_END_TIME, parent_element=promo_card_element),
            f'Не нашли время окончания акции с локатором {PromosPageLocators.PROMO_CARD_END_TIME}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_PROMO_DESCRIPTION, parent_element=promo_card_element),
            f'Не нашли описание акции с локатором {PromosPageLocators.PROMO_CARD_PROMO_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_BUTTON, parent_element=promo_card_element),
            f'Не нашли кнопку "Получить бонус" с локатором {PromosPageLocators.PROMO_CARD_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromosPageLocators.PROMO_CARD_FOOTER, parent_element=promo_card_element),
            f'Не нашли футер карточки с локатором {PromosPageLocators.PROMO_CARD_FOOTER}',
        )

    @allure.step('Получение списка карточек игр в разделе "Промо"')
    def get_promo_cards_elements(self):
        return self.get_visible_elements(PromosPageLocators.PROMO_CARD)

    @allure.step('Получение списка id игр в разделе "Промо"')
    def get_promos_app_ids(self, config):
        promo_cards = self.get_promo_cards_elements()
        url_and_path = (
            ServiceURLBuilder(config)
            .remove_all_query_params()
            .add_path_segment(config.service_config.paths.app + '/')
            .build()
        )
        return [int(promo_card.get_attribute('href').replace(url_and_path, '')) for promo_card in promo_cards]

    @allure.step('Проверка текста на карточках игр в разделе "Промо"')
    def soft_check_texts_on_promo_cards(self, soft_assert: SoftAsserts, promo_card_element):
        content_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_CONTENT, parent_element=promo_card_element
        ).text
        title_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_PROMO_TITLE, parent_element=promo_card_element
        ).text
        end_time_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_END_TIME, parent_element=promo_card_element
        ).text
        promo_description_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_PROMO_DESCRIPTION, parent_element=promo_card_element
        ).text
        button_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_BUTTON, parent_element=promo_card_element
        ).text
        footer_text = self.get_visible_element(
            PromosPageLocators.PROMO_CARD_FOOTER, parent_element=promo_card_element
        ).text
        soft_assert.assert_true(content_text != '', 'Текст пустой!')
        soft_assert.assert_true(title_text != '', 'Текст пустой!')
        soft_assert.assert_true(end_time_text != '', 'Текст пустой!')
        soft_assert.assert_true(promo_description_text != '', 'Текст пустой!')
        soft_assert.assert_true(button_text != '', 'Текст пустой!')
        soft_assert.assert_true(footer_text != '', 'Текст пустой!')


class PromoOnboarding(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PromoOnboardingLocators.PROMO_ONBOARDING, 13
        ), f'Не нашли элемент с локатором {PromoOnboardingLocators.PROMO_ONBOARDING}'

    @allure.step('Проверка ключевых элементов Промо онбординга')
    def soft_check_elements_on_promo_onboarding(self, soft_assert: SoftAsserts, rewarded=False):
        """Метод, для проверки ключевых элементов Промо онбординга.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_SLIDE_TITLE),
            f'Не нашли заголовок слайда с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_SLIDE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_SLIDE_SUBTITLE),
            f'Не нашли подзаголовок слайда с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_SLIDE_SUBTITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_BUTTON),
            f'Не нашли кнопку "Добавить на домашний экран" с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_NEXT_SLIDE_BUTTON),
            f'Не нашли кнопку переключения следующего слайда с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_NEXT_SLIDE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_PREVIOUS_SLIDE_BUTTON),
            f'Не нашли кнопку переключения предыдущего слайда с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_PREVIOUS_SLIDE_BUTTON}',
        )
        if self.driver.is_mobile:
            if rewarded:
                soft_assert.assert_true(
                    self.is_element_present(
                        PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE_REWARDED, timeout=20
                    ),
                    f'Не нашли кнопку "Закрыть" с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE_REWARDED}',
                )
            else:
                soft_assert.assert_true(
                    self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE),
                    f'Не нашли кнопку "Закрыть" с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE}',
                )
        else:
            if rewarded:
                soft_assert.assert_true(
                    self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_REWARDED, timeout=20),
                    f'Не нашли крестик закрытия с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_REWARDED}',
                )
            else:
                soft_assert.assert_true(
                    self.is_element_present(PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON),
                    f'Не нашли крестик закрытия с локатором {PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON}',
                )

    @allure.step('Закрытие Промо онбординга')
    def close_onboarding(self):
        locator = (
            PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE
            if self.driver.is_mobile
            else PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON
        )
        self.element_clickable(locator, timeout=15).click()

    @allure.step('Закрытие rewarded Промо онбординг')
    def close_rewarded_onboarding(self):
        locator = (
            PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE_REWARDED
            if self.driver.is_mobile
            else PromoOnboardingLocators.PROMO_ONBOARDING_CLOSE_BUTTON_REWARDED
        )
        self.element_clickable(locator, timeout=15).click()

    @allure.step('Нажатие кнопки в онбординге')
    def click_onboarding_btn(self):
        onboarding_button = self.get_visible_element(PromoOnboardingLocators.PROMO_ONBOARDING_BUTTON, timeout=6)
        self.click_through(
            onboarding_button
        )  # Используется для стабильного клика по кнопке, расположенной в компоненте с автоперелистыванием слайдов.

    @allure.step('Проверка отображения текста Промо онбординга')
    def is_promo_onboarding_slide_subtitle_displayed(self):
        return self.get_visible_element(PromoOnboardingLocators.PROMO_ONBOARDING_SLIDE_SUBTITLE).is_displayed()
