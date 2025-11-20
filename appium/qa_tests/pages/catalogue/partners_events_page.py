import allure

from locators.partners_events_locators import PartnerEventsPageLocators
from locators.partners_events_locators import PartnerEventsInfoPageLocators
from locators.partners_events_locators import PartnerFeedBlockLocators


from pages.catalogue.catalogue_pages import CommonCataloguePage


class PartnerEventsFeedBlockPage(CommonCataloguePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PartnerFeedBlockLocators.BLOCK, 5
        ), f'Не нашли элемент с локатором {PartnerFeedBlockLocators.BLOCK}'

    def soft_check_partner_event_block(self, soft_assert):
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_HEADER, 5),
            f'Не нашли заголовок блока с локатором {PartnerFeedBlockLocators.BLOCK_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_HEADER_LOGO, 5),
            f'Не нашли лого партнера с локатором {PartnerFeedBlockLocators.BLOCK_HEADER_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_DESCRIPTION, 5),
            f'Не нашли описание блока с локатором {PartnerFeedBlockLocators.BLOCK_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_DESCRIPTION_LINK, 5),
            f'Не нашли ссылку на доп информацию с локатором {PartnerFeedBlockLocators.BLOCK_DESCRIPTION_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_CAROUSEL, 5),
            f'Не нашли карусель с играми в блоке партнера с локатором {PartnerFeedBlockLocators.BLOCK_CAROUSEL}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerFeedBlockLocators.BLOCK_CAROUSEL_GAME, 5),
            f'Не нашли игры в карусели с локатором {PartnerFeedBlockLocators.BLOCK_CAROUSEL_GAME}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(PartnerFeedBlockLocators.BLOCK_MAIN_IMAGE, 5),
                f'Не нашли картинку карты банка с локатором {PartnerFeedBlockLocators.BLOCK_MAIN_IMAGE}',
            )

    @allure.step('Открытие окна информации акции')
    def get_opened_partner_info_block(self, driver):
        element = self.element_clickable(PartnerFeedBlockLocators.BLOCK_DESCRIPTION_LINK)
        self.click_through(element)
        return PartnerEventsInfoPage(driver)


class PartnerEventsInfoPage(CommonCataloguePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PartnerEventsInfoPageLocators.MODULE_POPUP, 5
        ), f'Не нашли элемент с локатором {PartnerEventsInfoPageLocators.MODULE_POPUP}'

    def soft_check_partner_info_module(self, soft_assert):
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsInfoPageLocators.PARTNER_LOGO, 5),
            f'Не нашли логотип партнера {PartnerEventsInfoPageLocators.PARTNER_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsInfoPageLocators.TITLE, 5),
            f'Не нашли заголовок в окне информации партнера {PartnerEventsInfoPageLocators.TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsInfoPageLocators.DETAILS, 5),
            f'Не нашли описание в окне информации партнера {PartnerEventsInfoPageLocators.DETAILS}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsInfoPageLocators.DETAILS_LINKS, 5),
            f'Не нашли ссылки на акцию в окне информации партнера {PartnerEventsInfoPageLocators.DETAILS_LINKS}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsInfoPageLocators.BUTTON, 5),
            f'Не нашли кнопку акции в окне информации партнера {PartnerEventsInfoPageLocators.BUTTON}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(PartnerEventsInfoPageLocators.CLOSE_BUTTON, 5),
                f'Не нашли крестик закрытия окна информации партнера {PartnerEventsInfoPageLocators.CLOSE_BUTTON}',
            )

    def close(self):
        if self.driver.is_mobile:
            # быстрого решения пока нет, вернусь позже
            pass
        else:
            self.click_through(self.get_visible_element(PartnerEventsInfoPageLocators.CLOSE_BUTTON))


class PartnerEventsPage(CommonCataloguePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PartnerEventsPageLocators.GENERAL_BLOCK, 5
        ), f'Не нашли элемент с локатором {PartnerEventsPageLocators.GENERAL_BLOCK}'

    def soft_check_partner_content(self, soft_assert):
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsPageLocators.PARTNER_IMAGE, 5),
            f'Не нашли логотип партнера с локатором {PartnerEventsPageLocators.PARTNER_IMAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsPageLocators.PARTNER_TITLE, 5),
            f'Не нашли заголовок партнера "Игры + акция от Т‑Банка" с локатором {PartnerEventsPageLocators.PARTNER_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsPageLocators.PARTNER_CONTENT, 5),
            f'Не нашли условия акции партнера с локатором {PartnerEventsPageLocators.PARTNER_CONTENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsPageLocators.PARTNER_CONTENT_LINK, 5),
            f'Не нашли ссылку на условия акции партнера с локатором {PartnerEventsPageLocators.PARTNER_CONTENT_LINK}',
        )
        soft_assert.assert_true(
            self.is_element_present(PartnerEventsPageLocators.PARTNER_BUTTON, 5),
            f'Не нашли кнопку с локатором {PartnerEventsPageLocators.PARTNER_BUTTON}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(PartnerEventsPageLocators.PARTNER_CARD_IMAGE, 5),
                f'Не нашли картинку карты партнера с локатором {PartnerEventsPageLocators.PARTNER_CARD_IMAGE}',
            )
