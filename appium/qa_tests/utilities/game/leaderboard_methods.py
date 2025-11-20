import allure

from utilities.common.utils import paste_data_using_hotkeys
from locators.app_page_locators import AppPageLocators
from locators.external_elements_locators import UtilityLocators
from pages.base_pages import BasePage
from bs4 import BeautifulSoup as soup


@allure.step('Получение топ-10 списка игроков из лидерборда')
def get_leaderboard_data(driver):
    leaderboard_page = BasePage(driver)
    leaderboard_page.get_visible_element(AppPageLocators.LEADERBOARD)
    parsed_html = soup(driver.page_source, 'html.parser')
    td_player_names = parsed_html.findAll('td', attrs={'class': 'game-leaderboard-row__name'})
    leaderboard_data = []
    for player_name in td_player_names:
        assert player_name.text != '', 'Строка с именем игрока оказалась пустой'
        leaderboard_data.append(player_name.text)
    assert len(leaderboard_data) != 0, 'Не найдено ни одного игрока в лидерборде'
    return leaderboard_data


@allure.step('Проверка буфера обмена на наличие текста {required_text}')
def check_clipboard(driver, config, required_text, strict=False):
    html = '<html><body>\n paste <input type="text" name="paste" id="paste" value=""><BR>\n</body></html>'
    driver.get(f'data:text/html;charset=utf-8,{html}')
    page = BasePage(driver)
    paster = page.get_present_element(UtilityLocators.PASTE_ELEMENT)
    paster.click()
    paste_data_using_hotkeys(config, paster)

    paster_value = page.get_present_element(UtilityLocators.PASTE_ELEMENT).get_attribute('value')
    if strict:
        checked = paster_value == required_text
    else:
        checked = required_text in paster_value
    assert checked, f'Expected {required_text} in clipboard, but got {paster_value}'
