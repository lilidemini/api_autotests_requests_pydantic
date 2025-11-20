import pytest
from native.pages.start_screen_page import StartScreenPages


@pytest.fixture
def skip_welcome_screen(driver):
    """Фикстура, чтобы пройти стартовый экран приложения кнопкой "Играть"""
    start_screen = StartScreenPages(driver)
    start_screen.click_start_screen_button()
