import allure
import pytest

from data.inapp_data import NON_EXISTING_PURCHASE_ID
from pages.currency.inapp_dialogue_pages import InAppDialogue
from pages.currency.no_inapp_purchases_page import NoInAppPurchasesPage
from locators.sdk_locators import SDKLocators
from locators.game_page_locators import GamePageLocators
from pages.base_pages import BasePage


@allure.step('Подготовка тестов SDK')
def prepare_sdk_tests(driver, config, page):
    if "prestable" not in config.MAIN_URL:
        pytest.skip("Not prestable, skipping SDK tests", allow_module_level=True)
    driver.get(config.start_url(url=config.SDK_URL))
    sdk_page = BasePage(driver)
    sdk_page.get_visible_element(page).click()
    sdk_page.switch_to_window(-1)
    sdk_page.element_clickable(GamePageLocators.PLAY_BUTTON, 10).click()


@allure.step('Проверка наличия sticky рекламы через SDK')
def check_sdk_sticky_showing(opened_page):
    result = opened_page.get_visible_element(SDKLocators.STICKY_RESULT)
    return True if 'true' in result.text else False


@allure.step('Проверка отсутствия sticky рекламы через SDK')
def check_sdk_sticky_not_showing(page):
    result = page.get_visible_element(SDKLocators.STICKY_RESULT)
    return True if 'false' in result.text else False


@allure.step('Вызываем окно внутриигровой покупки')
def open_window_in_app_purchase(game_page, purchase_item=NON_EXISTING_PURCHASE_ID):
    """По умолчанию открывает несуществующую покупку, чтобы открыть окно покупки, нужно передать id предмета"""
    script = f"""
        let testPayments = null;
        YaGames.init().then(ysdk => {{
            ysdk.getPayments().then(_payments => {{
                testPayments = _payments;
                testPayments.purchase('{purchase_item}')
            }}).catch(err => {{
                console.error(err)
            }});
        }}); """
    game_page.execute_sdk_script(script)
    return (
        NoInAppPurchasesPage(game_page.driver)
        if purchase_item == NON_EXISTING_PURCHASE_ID
        else InAppDialogue(game_page.driver)
    )
