import allure
from utilities.common.utils import measure_distance
from pages.base_pages import BasePage


class BaseStickyBanner(BasePage):
    def __init__(self, driver, locator=None):
        super().__init__(driver, locator)
        self.location = None

    @allure.step('Проверяем расположение sticky баннеров')
    def check_sticky_banners_position(self, element, expected_x_coord=0, expected_y_coord=0, max_allow_distance=0):
        """
        Метод, в котором мы получаем фактические координаты sticky баннеров,
        сравниваем их с ожидаемыми координатами и проверяем,
        находятся ли фактически полученные координаты в пределах допустимой погрешности относительно ожидаемых координат.
        Аргументы на вход:
        element – WebElement sticky
        expected_x_coord -- ожидаемая координата по оси X
        expected_y_coord -- ожидаемая координата по оси Y
        max_allow_distance -- максимально допустимая погрешность между фактическими и ожидаемыми координатами в пикселях.
        Упадёт, если отклонение между фактическими координатами элемента и ожидаемыми
        будет > максимально допустимого расстояния (погрешности) между ними.
        """
        coord = (int(element.location['x']), int(element.location['y']))
        expected_coord = (expected_x_coord, expected_y_coord)
        distance = measure_distance(coord, expected_coord)
        assert distance <= max_allow_distance, (
            f'Полученные координаты: {coord[0]} и {coord[1]} не находятся в пределах допустимой погрешности '
            f'относительно ожидаемых '
            f'координат {expected_x_coord} и {expected_y_coord}'
        )
