from locators.admin_dev_page_locators import (
    AdminDraftPageApplicationSettingsTabLocators,
    AdminAILocators,
    AdminDistributionTabLocators,
    AdminDraftPageApplicationReviewsTabLocators,
    AdminDraftPageApplicationLeaderboardsTabLocators,
    AdminDraftPageApplicationPromotionsTabLocators,
    AdminDraftPageApplicationMetricsInapTabLocators,
    AdminDraftPageApplicationPurchasesTabLocators,
    AdminDraftPageFrameLocators,
    AdminDraftPageABExperimentLaunch,
    AdminMetricsLocators,
    AdminDraftPageApplicationAdsTabLocators,
    AdminDraftPagePromoCampaignLocators,
    AdminDevPageApplicationsDraftLocators,
    AdminDraftPagePublishDraftLocators,
    AdminDraftPageApplicationPanelLocators,
    AdminFlagsTabLocators,
    AdminExperimentsTabLocators,
)
import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from pages.base_pages import BasePage


class ScopesPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_visible(
            AdminDraftPageApplicationPanelLocators.PAGE,
        ), f'Не нашли элемент с локатором {AdminDraftPageApplicationPanelLocators.PAGE}'

    @allure.step('Проверка доступности табов для роли "Владелец приложения"')
    def soft_check_visible_tabs_for_owner_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных табов черновика для роли Владелец приложения.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Не нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Не нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Не нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Не нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Не нашли таб "AB-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Не нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Не нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Не нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Не нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Не нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Не нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Не нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Не нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Не нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности табов для роли "Разработчик"')
    def soft_check_visible_tabs_for_developer_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных и скрытых табов черновика для роли Разработчик.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Не нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Не нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Не нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Не нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Не нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Не нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Не нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Не нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Нашли таб "A/B-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности табов для роли "Администратор"')
    def soft_check_visible_tabs_for_admin_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных табов черновика для роли Администратор.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Не нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Не нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Не нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Не нашли таб "AB-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Не нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Не нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Не нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Не нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Не нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Не нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Не нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Не нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности табов для роли "Менеджер рекламы"')
    def soft_check_visible_tabs_for_manager_ads_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных и скрытых табов черновика для роли Менеджер рекламы.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Не нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Нашли таб "A/B-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности табов для роли "Менеджер приложений"')
    def soft_check_visible_tabs_for_manager_apps_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных табов черновика для роли Менеджер приложений.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Не нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Не нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Не нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Не нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Не нашли таб "AB-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Не нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Не нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Не нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности табов для роли "Поддержка"')
    def soft_check_visible_tabs_for_support_role(self, soft_assert: SoftAsserts):
        """Метод, для проверки доступных табов черновика для роли Поддержка.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB),
            f'Не нашли таб "Опубликовано" с локатором {AdminDraftPagePublishDraftLocators.PUBLISHED_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDevPageApplicationsDraftLocators.DRAFT_TAB),
            f'Не нашли таб "Черновик" с локатором {AdminDevPageApplicationsDraftLocators.DRAFT_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB),
            f'Не нашли таб "AB-тест иконок" с локатором {AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminFlagsTabLocators.FLAGS_TAB),
            f'Не нашли таб "Флаги" с локатором {AdminFlagsTabLocators.FLAGS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB),
            f'Не нашли таб "Отзывы" с локатором {AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminExperimentsTabLocators.EXPERIMENTS_TAB),
            f'Нашли таб "Эксперименты" с локатором {AdminExperimentsTabLocators.EXPERIMENTS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB),
            f'Нашли таб "Инап-покупки" с локатором {AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB),
            f'Нашли таб "Метрики покупок" с локатором {AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB),
            f'Нашли таб "Лидерборды" с локатором {AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDistributionTabLocators.DISTRIBUTION_TAB),
            f'Нашли таб "Страны и регионы" с локатором {AdminDistributionTabLocators.DISTRIBUTION_CONTENT}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB),
            f'Нашли таб "Настройки" с локатором {AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON),
            f'Нашли таб "Промоакции" с локатором {AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminMetricsLocators.METRICS_TAB),
            f'Нашли таб "Метрики" с локатором {AdminMetricsLocators.METRICS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB),
            f'Нашли таб "Панель управления" с локатором {AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPageApplicationAdsTabLocators.ADS_TAB),
            f'Нашли таб "Реклама" с локатором {AdminDraftPageApplicationAdsTabLocators.ADS_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_false(
            self.is_element_present(AdminDraftPagePromoCampaignLocators.DIRECT_TAB),
            f'Нашли таб "Продвижение" с локатором {AdminDraftPagePromoCampaignLocators.DIRECT_TAB}. Ожидали, что таб будет скрыт',
        )
        soft_assert.assert_true(
            self.is_element_present(AdminAILocators.AI_TAB),
            f'Не нашли таб "AI-описания" с локатором {AdminAILocators.AI_TAB}. Проверить доступность таба руками под соответствующей ролью',
        )

    @allure.step('Проверка доступности таба "Панель управления"')
    def check_application_panel_tab(self):
        self.get_visible_element(AdminDraftPageApplicationPanelLocators.APPLICATION_PANEL_TAB)

    @allure.step('Проверка доступности таба "Опубликовано"')
    def check_published_tab(self):
        self.element_clickable(AdminDraftPagePublishDraftLocators.PUBLISHED_TAB).click()
        self.get_visible_element(AdminDraftPagePublishDraftLocators.OBJECT)

    @allure.step('Проверка доступности таба "Черновик"')
    def check_draft_tab(self):
        self.element_clickable(AdminDevPageApplicationsDraftLocators.DRAFT_TAB).click()
        self.get_visible_element(
            AdminDevPageApplicationsDraftLocators.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_SELECTED
        )

    @allure.step('Проверка доступности таба "Продвижение"')
    def check_direct_tab(self):
        self.element_clickable(AdminDraftPagePromoCampaignLocators.DIRECT_TAB).click()
        self.get_visible_element(AdminDraftPagePromoCampaignLocators.DIRECT_PROMO_BLOCK)

    @allure.step('Проверка доступности таба "Реклама"')
    def check_ads_tab(self):
        self.element_clickable(AdminDraftPageApplicationAdsTabLocators.ADS_TAB).click()
        self.get_visible_element(AdminDraftPageApplicationAdsTabLocators.ADS_TAB_MAIL_ELEMENT)

    @allure.step('Проверка доступности таба "Метрики"')
    def check_metrics_tab(self):
        self.element_clickable(AdminMetricsLocators.METRICS_TAB).click()
        self.element_invisible(AdminMetricsLocators.THROBBER, timeout=20.0)
        self.get_visible_element(AdminMetricsLocators.CONTENT)

    @allure.step('Проверка доступности таба "A/B-тест иконок"')
    def check_ab_tab(self):
        self.scroll_to_bottom()
        self.element_clickable(AdminDraftPageABExperimentLaunch.DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB).click()
        self.get_visible_element(AdminDraftPageABExperimentLaunch.ABT_CONTENT)

    @allure.step('Проверка доступности таба "Флаги"')
    def check_flags_tab(self):
        self.element_clickable(AdminFlagsTabLocators.FLAGS_TAB).click()
        self.get_visible_element(AdminDraftPageFrameLocators.FRAME)

    @allure.step('Проверка доступности таба "Инап-покупки"')
    def check_purchases_tab(self):
        self.element_clickable(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TAB).click()
        self.get_visible_element(AdminDraftPageApplicationPurchasesTabLocators.PURCHASES_TABLE)

    @allure.step('Проверка доступности таба "Метрики покупок"')
    def check_metrics_inap_tab(self):
        self.element_clickable(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_TAB).click()
        # страница с метриками иногда долго грузится на тестовых стендах
        self.element_invisible(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_THROBBER, timeout=25.0)
        self.get_visible_element(AdminDraftPageApplicationMetricsInapTabLocators.METRICS_INAP_CONTENT)

    @allure.step('Проверка доступности таба "Лидерборды"')
    def check_leaderboards_tab(self):
        leaderboard_tab = self.element_clickable(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB)
        self.click_through_action(leaderboard_tab)
        self.get_visible_element(AdminDraftPageApplicationLeaderboardsTabLocators.LEADERBOARDS_TAB_APPLICATION_OBJECT)

    @allure.step('Проверка доступности таба "Промоакции"')
    def check_promotions_tab(self):
        self.element_clickable(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON).click()
        self.get_visible_element(AdminDraftPageApplicationPromotionsTabLocators.PROMOTIONS_TAB_BUTTON_CREATE_PROMO)

    @allure.step('Проверка доступности таба "Отзывы"')
    def check_reviews_tab(self):
        self.element_clickable(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB).click()
        self.get_visible_element(AdminDraftPageApplicationReviewsTabLocators.REVIEWS_TAB_REVIEWS_TITLE)

    @allure.step('Проверка доступности таба "Страны и регионы"')
    def check_distribution_tab(self):
        tab = self.element_clickable(AdminDistributionTabLocators.DISTRIBUTION_TAB)
        self.click_through_action(tab)
        self.get_visible_element(AdminDistributionTabLocators.DISTRIBUTION_CONTENT)

    @allure.step('Проверка доступности таба "Настройки"')
    def check_settings_tab(self):
        tab = self.element_clickable(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB)
        self.click_through_action(tab)
        self.get_visible_element(AdminDraftPageApplicationSettingsTabLocators.SETTINGS_TAB_TITLE)

    @allure.step('Проверка доступности таба "AI-описания"')
    def check_ai_tab(self):
        self.element_clickable(AdminAILocators.AI_TAB).click()
        self.get_visible_element(AdminAILocators.AI_DESCRIPTION)
