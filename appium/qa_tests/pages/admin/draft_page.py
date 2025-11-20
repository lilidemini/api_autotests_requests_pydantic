import time

from utilities.common.utils import upload_file
from locators.admin_dev_page_locators import (
    AdminDevPageApplicationsDraftLocators,
    AdminDraftPageUploadFiles,
    AdminDraftPagePlatformsForDevLocators,
)
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common.exceptions import TimeoutException
import allure
import pytest


class DraftPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE
        ), f'Не нашли элемент с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE}'

    @allure.step('Проверка ключевых элементов на странице черновика')
    def soft_check_common_elements_on_app_draft_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов страницы черновика приложения софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE_APPLICATION_INFO_TITLE
            ),
            f'Не нашли заголовок с названием игры в шапке с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE_APPLICATION_INFO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_TITLE_SELECTED
            ),
            f'Не нашли активный таб с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_TITLE_SELECTED}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_METRICS
            ),
            f'Не нашли таб "Метрики" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_METRICS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PURCHASES
            ),
            f'Не нашли таб "Покупки" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PURCHASES}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_ADVERTISING
            ),
            f'Не нашли таб "Реклама" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_ADVERTISING}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_LEADERBOARDS
            ),
            f'Не нашли таб "Лидерборды" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_LEADERBOARDS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PROMOS
            ),
            f'Не нашли таб "Промоакции" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PROMOS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_REVIEWS
            ),
            f'Не нашли таб "Отзывы" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_REVIEWS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_SETTINGS
            ),
            f'Не нашли таб "Настройки" в боковом меню в черновике с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_SETTINGS}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_CREATE_BUTTON
            ),
            f'Не нашли кнопку в виде плюса (добавления нового языка) с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_CREATE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_SELECTED
            ),
            f'Не нашли таб с выбранным языком в шапке с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_SELECTED}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_ENGLISH
            ),
            f'Не нашли таб с английским языком в шапке с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_ENGLISH}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_REMOVE_ICON
            ),
            f'Не нашли крестик закрытия у табов с языками в шапке с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_REMOVE_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANG_PERCENT
            ),
            f'Не нашли полосу процентаж (процент заполненности) у языка с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANG_PERCENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_TITLE
            ),
            f'Не нашли заголовок "Игра переведена на" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_BUTTON
            ),
            f'Не нашли рекомендуемые языки перевода с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_TITLE
            ),
            f'Не нашли заголовок поля "Название" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_INPUT_FIELD
            ),
            f'Не нашли инпут "Название" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_TITLE
            ),
            f'Не нашли заголовок "Описание для SEO" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Описание для SEO" с локатором {AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_TITLE
            ),
            f'Не нашли заголовок "Об игре" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Об игре" с локатором {AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_TITLE
            ),
            f'Не нашли заголовок "Как играть" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Как играть" с локатором {AdminDevPageApplicationsDraftLocators.APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_TITLE
            ),
            f'Не нашли заголовок "Версия" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Версия" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_TITLE
            ),
            f'Не нашли заголовок "Категории" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_SELECT_CONTROL
            ),
            f'Не нашли селект поля "Категории" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_SELECT_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_TITLE
            ),
            f'Не нашли заголовок "Теги" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Теги" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_TITLE
            ),
            f'Не нашли заголовок "Ключевые слова" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_INPUT_FIELD
            ),
            f'Не нашли инпут поля "Ключевые слова" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_INPUT_FIELD}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TITLE
            ),
            f'Не нашли заголовок "Иконка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_BUTTON_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля "Иконка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_BUTTON_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TEXT
            ),
            f'Не нашли текст "Изображение отсутствует" у примера иконки с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_TITLE
            ),
            f'Не нашли заголовок "Обложка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_BUTTON_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля "Обложка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_BUTTON_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_PROMO_MATERIALS_TITLE_HEADER
            ),
            f'Не нашли заголовок "Промо-материалы" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_PROMO_MATERIALS_TITLE_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_VERTICAL_VIDEO_TITLE
            ),
            f'Не нашли заголовок "Вертикальное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_VERTICAL_VIDEO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_VERTICAL_VIDEO_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля '
            f'"Вертикальное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_VERTICAL_VIDEO_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_HORIZONTAL_VIDEO_TITLE
            ),
            f'Не нашли заголовок "Горизонтальное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_HORIZONTAL_VIDEO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_HORIZONTAL_VIDEO_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля'
            f' "Горизонтальное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_HORIZONTAL_VIDEO_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_TITLE
            ),
            f'Не нашли заголовок "Gif-изображение" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля '
            f'"Gif-изображение" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_TITLE
            ),
            f'Не нашли заголовок "Архив" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля "Архив" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_TITLE_HEADER
            ),
            f'Не нашли заголовок "Инструкции" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_TITLE_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_TITLE
            ),
            f'Не нашли заголовок '
            f'"Ориентация скриншотов" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_BUTTON
            ),
            f'Не нашли кнопку ориентации(Альбомная) '
            f'в блоке Инструкции с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_TITLE
            ),
            f'Не нашли заголовок "Добавьте скриншоты" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля '
            f'"Добавьте скриншоты" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_TITLE
            ),
            f'Не нашли заголовок "Возрастной рейтинг" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_BUTTON
            ),
            f'Не нашли кнопку выбора возрастного рейтинга с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_SUPPORTED_PLATFORM_TITLE
            ),
            f'Не нашли заголовок "Поддерживаемые платформы" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_SUPPORTED_PLATFORM_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_ORIENTATION_TITLE
            ),
            f'Не нашли заголовок "Ориентация" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_ORIENTATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_TITLE
            ),
            f'Не нашли заголовок "Игра использует облачные сохранения" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_CHECKBOX_CONTROL
            ),
            f'Не нашли инпут поля '
            f'"Игра использует облачные сохранения" локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_CHECKBOX_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_LAST_MODIFICATION_TITLE
            ),
            f'Не нашли заголовок "Последнее изменение" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_LAST_MODIFICATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_TITLE
            ),
            f'Не нашли заголовок "Отсроченная публикация" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_CHECKBOX_CONTROL
            ),
            f'Не нашли инпут поля '
            f'"Отсроченная публикация" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_CHECKBOX_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_TITLE
            ),
            f'Не нашли заголовок "Комментарий разработчика" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_INPUT
            ),
            f'Не нашли инпут поля "Комментарий разработчика" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE_HEADER
            ),
            f'Не нашли заголовок "Рекламные видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE_HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE
            ),
            f'Не нашли заголовок "Рекламное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_BUTTON_ATTACH_CONTROL
            ),
            f'Не нашли инпут поля "Рекламное видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_BUTTON_ATTACH_CONTROL}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SAVE
            ),
            f'Не нашли кнопку "Сохранить" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SAVE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SUBMIT_FOR_MODERATION
            ),
            f'Не нашли кнопку "Отправить на модерацию" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SUBMIT_FOR_MODERATION}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTON_MORE
            ),
            f'Не нашли кнопку три точки в стики-панели управления с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTON_MORE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_SELECT
            ),
            f'Не нашли кнопку "Категории" в разделе "Категории" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_SELECT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_HINT
            ),
            f'Не нашли хинт у поля "Архив" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADV_VIDEOS_HINT
            ),
            f'Не нашли хинт у поля "Рекламные видео" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADV_VIDEOS_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GAME_NAME_HINT
            ),
            f'Не нашли хинт у поля "Название" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GAME_NAME_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_HINT
            ),
            f'Не нашли хинт у поля "Об игре" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_HINT
            ),
            f'Не нашли хинт у поля "Описание для SEO" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_HINT
            ),
            f'Не нашли хинт у поля "Как играть" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_HINT}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ICON_TEXT),
            f'Не нашли текст подсказки поля "Иконка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ICON_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_MASKABLE_ICON_TEXT
            ),
            f'Не нашли текст подсказки поля "Maskable иконка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_MASKABLE_ICON_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_COVER_TEXT
            ),
            f'Не нашли текст подсказки поля "Обложка" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_COVER_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_HINT
            ),
            f'Не нашли хинт у поля "Инструкции" с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_HINT}',
        )

    @allure.step('Проверка ключевых элементов поддерживаемых платформ')
    def soft_check_elements_on_platform_for_dev_list(self, soft_assert: SoftAsserts):
        """Метод, для проверки поддерживаемых платформ в списке платформ софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePlatformsForDevLocators.DESKTOP),
            f'Не нашли инпут десктоп с локатором {AdminDraftPagePlatformsForDevLocators.DESKTOP}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePlatformsForDevLocators.MOBILE),
            f'Не нашли инпут мобайл с локатором {AdminDraftPagePlatformsForDevLocators.MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePlatformsForDevLocators.IOS),
            f'Не нашли инпут IOS с локатором {AdminDraftPagePlatformsForDevLocators.IOS}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePlatformsForDevLocators.ANDROID),
            f'Не нашли инпут андройд с локатором {AdminDraftPagePlatformsForDevLocators.ANDROID}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePlatformsForDevLocators.TV),
            f'Не нашли инпут TV с локатором {AdminDraftPagePlatformsForDevLocators.TV}',
        )

    def check_redirect_to_draft(self, draft_url_with_debug=False):
        if draft_url_with_debug:
            button = self.get_visible_element(AdminDraftPageUploadFiles.BUTTON_OPEN_DRAFT_WITH_DEBUG)
            expected_param = '?debug-mode=16&draft=true&lang=ru'
        else:
            button = self.get_visible_element(AdminDraftPageUploadFiles.BUTTON_OPEN_DRAFT)
            expected_param = '?draft=true&lang=ru'

        admin_url = self.driver.current_url
        button.click()
        self.switch_to_window(1)
        current_url = self.driver.current_url
        with allure.step('Проверка, что осуществился переход на внешнюю страницу с черновиком игры в каталоге'):
            assert (
                admin_url not in current_url
            ), 'Ожидали, что по клику на кнопку произойдет редирект в черновик игры в каталоге, но все еще видим админку'
        with allure.step(f'Проверка параметра {expected_param} в урле черновика игры в каталоге'):
            assert expected_param in current_url, f'В текущем урле {current_url} не найдены параметры {expected_param}'


class EditingDraftMethods(BasePage):
    """Методы и элементы для редактирования черновика админки"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE, 7
        ), f'Не нашли элемент с локатором {AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE}'

    @allure.step('Получить элемент инпута загрузки архива')
    def get_upload_archive_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.ARCHIVE_ATTACH_CONTROL)

    @allure.step('Получить элемент инпута загрузки иконки')
    def get_upload_icon_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.ICON_BUTTON_ATTACH_CONTROL, 10)

    @allure.step('Получить элемент инпута загрузки обложки')
    def get_upload_cover_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.COVER_BUTTON_ATTACH_CONTROL, 10)

    @allure.step('Получить элемент инпута загрузки мобильных скриншотов')
    def get_upload_mobile_screenshot_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL, 10)

    @allure.step('Получить элемент инпута загрузки портретных видео')
    def get_upload_port_video_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.PORTRAIT_VIDEO_BUTTON_ATTACH_CONTROL)

    @allure.step('Получить элемент инпута загрузки gif-изображения')
    def get_upload_gif_image_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.GIF_BUTTON_ATTACH_CONTROL)

    @allure.step('Получить элемент инпута загрузки промо материалов')
    def get_upload_ad_video_button_element(self):
        return self.get_present_element(AdminDraftPageUploadFiles.AD_VIDEO_BUTTON_ATTACH_CONTROL)

    @allure.step('Загрузка видео типа {video_type} в черновик')
    def upload_and_check_video_materials(self, video_type):
        if video_type == 'video_ad':
            path_to_video = './data/admin_draft_files/landvideo.mp4'
            button_video_attach_control = self.get_upload_ad_video_button_element()
        else:
            path_to_video = './data/admin_draft_files/portvideo.mp4'
            button_video_attach_control = self.get_upload_port_video_button_element()
        self.scroll_to_web_element(button_video_attach_control)
        with allure.step(f'Загрузка видео {video_type}'):
            upload_file(button_video_attach_control, path_to_video)
        with allure.step('Ожидание, что лоадер загрузки невидим'):
            self.element_invisible(AdminDraftPageUploadFiles.THROBBER, timeout=15.0)
        with allure.step('Проверяем появление крестика у видео'):
            self.get_visible_element(AdminDraftPageUploadFiles.CROSS_BUTTON)
        with allure.step('Сохранение изменений'):
            self.save_button_click()
        with allure.step('Проверка, что видео загружено'):
            self.get_visible_element(AdminDraftPageUploadFiles.VIDEO_PLACEHOLDER)
        with allure.step('Удаление видео'):
            self.cross_button_click()
        with allure.step('Сохранение изменений'):
            self.save_button_click()
        with allure.step('Проверка, что видео удалено'):
            self.element_invisible(AdminDraftPageUploadFiles.VIDEO_PLACEHOLDER)

    @allure.step('Загрузка картинки типа {picture_type} в черновик')
    def upload_icon_cover_gif_materials(self, picture_type):
        match picture_type:
            case 'icon':
                path_to_picture = './data/admin_draft_files/icon.png'
                button_picture_attach_control = self.get_upload_icon_button_element()
            case 'cover':
                path_to_picture = './data/admin_draft_files/cover.png'
                button_picture_attach_control = self.get_upload_cover_button_element()
            case _:
                path_to_picture = './data/admin_draft_files/gif.gif'
                button_picture_attach_control = self.get_upload_gif_image_button_element()
        self.scroll_to_web_element(button_picture_attach_control)
        with allure.step(f'Загрузка {picture_type} в черновике игры'):
            upload_file(button_picture_attach_control, path_to_picture)
        with allure.step('Ожидание, что лоадер загрузки невидим'):
            self.element_invisible(AdminDraftPageUploadFiles.THROBBER, timeout=15.0)
        with allure.step('Сохранение изменений'):
            self.save_button_click()

    @allure.step('Нажатие кнопки "Сохранить" в черновике')
    def save_button_click(self):
        save_button = self.get_visible_element(AdminDraftPageUploadFiles.BUTTON_SAVE)
        self.click_through(save_button)

    @allure.step('Нажатие крестика в черновике')
    def cross_button_click(self):
        cross_button = self.element_clickable(AdminDraftPageUploadFiles.CROSS_BUTTON)
        self.click_through(cross_button)

    @allure.step('Проверка, что архив обработан и в статусе "Файл проверен"')
    def wait_for_checked_status(self, max_wait_time):
        time.sleep(10)
        retry_count = max_wait_time // 10
        for attempt in range(retry_count):
            try:
                self.driver.refresh()
                self.get_visible_element(AdminDraftPageUploadFiles.LOAD_INDICATOR_FILE_VERIFIED)
                break
            except TimeoutException:
                if attempt < retry_count - 1:
                    time.sleep(10)
                else:
                    pytest.fail(f'Не дождались нужного статуса после более чем {max_wait_time} секунд ожидания.')

    @allure.step('Загрузка скриншотов в черновик для платформы {platform}')
    def upload_screenshots(self, platform):
        path_to_screenshots = [
            './data/admin_draft_files/screenshots_1.png',
            './data/admin_draft_files/screenshots_2.png',
        ]

        if platform == 'mobile':
            button_screenshots_attach_control = AdminDraftPageUploadFiles.MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL
        else:
            button_screenshots_attach_control = AdminDraftPageUploadFiles.DESKTOP_ADD_SCREENSHOTS_ATTACH_CONTROL

        for screenshot_path in path_to_screenshots:
            screenshot_upload_button = self.get_present_element(button_screenshots_attach_control)
            self.scroll_to_web_element(screenshot_upload_button)
            with allure.step(f'Загрузка скриншота {path_to_screenshots}'):
                upload_file(screenshot_upload_button, screenshot_path)
            with allure.step('Ожидание, что лоадер загрузки невидим'):
                self.element_invisible(AdminDraftPageUploadFiles.THROBBER, timeout=15.0)

    @allure.step('Поиск, включение и проверка тумблеров после сохранения')
    def check_switches(self):
        with allure.step('Проверка, что тумблер на согласие подключения AI-описания в черновике по дефолту активен'):
            ai_switch = self.get_present_element(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_AI_SWITCH
            )
            assert (
                ai_switch.get_attribute('aria-checked') == 'true'
            ), 'Проверить руками, что тумблер на согласие подключения AI-описания активен'
        with allure.step('Получение списка тумблеров и их активация'):
            self.scroll_to_bottom()
            switches_list = self.get_present_elements(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_SWITCH
            )
            self.scroll_screens(2)
            for switch in switches_list:
                self.click_through(switch)
        with allure.step('Проверка, что тумблеры активны после сохранения'):
            self.save_button_click()
            assert all(
                switch.get_attribute('aria-checked') == 'true' for switch in switches_list
            ), 'Проверить, что все тумблеры активны'

    @allure.step('Поиск, выбор и проверка тегов после сохранения')
    def check_tags(self):
        tag_input = self.get_visible_element(
            AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_INPUT_FIELD
        )
        self.scroll_to_click(tag_input)
        clicked_tags = 0
        for _ in range(3):
            try:
                tag = self.element_clickable(
                    AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAG
                ).click()
                clicked_tags += 1
            except TimeoutException:
                pytest.fail(f'Тег ({tag}) не найден или не кликабелен')
        with allure.step('Сохранение изменений'):
            self.save_button_click()
        with allure.step('Проверка, что теги отображаются на странице черновика после сохранения'):
            tag_pin = self.get_visible_elements(
                AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAG_PIN
            )
            assert clicked_tags == len(
                tag_pin
            ), f'Количество кликов ({clicked_tags}) не совпадает с количеством прикрепленных тегов ({len(tag_pin)})'
