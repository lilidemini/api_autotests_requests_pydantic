import datetime

import allure

from utilities.common.local_storage import LocalStorage
from locators.external_website_page_locators import ExternalWebsitePageLocators
from pages.base_pages import BasePage


@allure.step('Принимаем cookies на сайте партнёра')
def accept_cookies_on_distrib_site(driver):
    """Метод устанавливает куку "cookies_expire_date" со значением "сегодня" + 31 день вперёд.
    Это позволяет скрыть плашку о принятии cookies."""
    ls = LocalStorage(driver)
    date = datetime.datetime.now() + datetime.timedelta(days=31)
    ls.set('cookies_expire_date', f'"{date}"')


@allure.step('Обновление ссылки в iframe на {new_url}')
def update_iframe_url(driver, new_url, accept_cookies=False):
    if accept_cookies:
        accept_cookies_on_distrib_site(driver)
        driver.refresh()
    page = BasePage(driver)
    frame = page.get_visible_element(locator=ExternalWebsitePageLocators.YANDEX_FRAME, timeout=10)
    driver.execute_script(f"arguments[0].setAttribute('src','{new_url}')", frame)
    driver.switch_to.frame(frame)


@allure.step('Обновление ссылки в элементе на {link_to_replace}')
def update_href_in_web_element(driver, web_element, link_to_replace):
    script_to_be_executed = f"arguments[0].setAttribute('href','{link_to_replace}')"
    driver.execute_script(script_to_be_executed, web_element)
    return web_element


@allure.step('Удаление куки {cookie_name}')
def delete_exp_cookies(driver, cookie_name='yexp'):
    """Метод удаляет из браузера заданную куку. По умолчанию удаляет куку эксперимента, (например 1 - чистый яндекс)"""
    driver.delete_cookie(cookie_name)


@allure.step('Проверка попадания пользователя в выборку')
def get_sample_console_info(driver, samples):
    """Метод выводит в консоль информацию, попал ли пользователь в заданную выборку
    Вывод в консоль нужен, чтобы тест мог перехватить и проверить"""
    driver.execute_script(
        f"""var distribTestIds = appData.abt.testIds.filter(el => {samples}.includes(el));
        console.log(distribTestIds.length > 0 ? 'distribTestIds exist' : 'distribTestIds not exist');"""
    )
