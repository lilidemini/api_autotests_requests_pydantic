from common.common.base_enums import Platform

COMMON_DATA = dict(
    title="Сводная информация по",
    place_on_moderation_title="Площадка отправлена на модерацию",
    place_on_moderation_subtitle=(
        "Мы свяжемся с вами после того, как площадка "
        "пройдет модерацию. Модерация длится до 24 часов"
    ),
    no_place_title="Ни одна площадка не прошла модерацию",
    add_new_place_button="Подать новую площадку",
    select_scenario_title="Выберите, что будете рекламировать",
    scenario_types=[
        "Хочу рекламировать товар",
        "Хочу рекламировать магазин",
        "Хочу рекламировать подборки товаров или акций магазинов",
    ],
    scenario_descriptions=[
        "Найдите товар, а мы подберем подходящие магазины",
        "Найдите магазин, а алгоритм подберет оптимальную посадочную страницу",
        "Добавьте ссылки на конкретные страницы магазинов с товарами, акциями и др.",
    ],
    select_scenario_button="Выбрать",
    select_scenario_how_button="Как это работает?",
    select_scenario_footer="Пробуйте разные варианты рекламы — это может увеличить ваш доход",
)

MOBILE_SCENARIOS = [
    "Товары",
    "Магазины",
    "Подборки товаров или акций",
]

DESKTOP_SCENARIOS = [
    "Хочу рекламировать товар",
    "Хочу рекламировать магазин",
    "Хочу рекламировать подборки товаров или акций магазинов",
]


class PartnerBloggersOnboardingTestData:
    def __init__(self, platform: Platform):
        self.test_data = {
            Platform.MOBILE: COMMON_DATA | {"scenario_types": MOBILE_SCENARIOS},
            Platform.DESKTOP: COMMON_DATA | {"scenario_types": DESKTOP_SCENARIOS},
        }[platform]
