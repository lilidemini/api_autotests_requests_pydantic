from enum import Enum

from common.services.test_data import Service
from common.statistics.models import (
    ColumnModel,
    GraphInfo,
    OptionsModel,
    SeriesModel,
    StatisticsTestData,
    TableInfo,
    TitleModel,
    TotalModel,
)
from common.statistics.test_data.columns import (
    DEFAULT_COLUMNS,
    Columns,
)

DEFAULT_TIME_PERIOD = 90
MONTH_TIME_PERIOD = "month"
LAST_MONTH_TIME_PERIOD = "last_month"
MAX_MONTH = 12
DEVIATION = 0.01
MAXIMUM_ROWS_NUMBER = 100
ROWS_DEVIATION = 50
DAYS = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]
DEFAULT_CURRENCY = 1
CURRENCY = {1: "$", 2: "₽", 3: "€"}
CURRENCY_BY_LABEL = {"USD": "$", "RUB": "₽", "EUR": "€"}


class TablesData(Enum):
    MARKET = StatisticsTestData(
        service=Service.MARKET,
        slug="market_reward",
        partner_rewards=[
            "default_fixed_partner_reward_metric",
            "partner_share_for_marketactivations",
            "mmarketrsstatistics_partner_wo_nds",
            "mmarketapprovedordersstatistics_partner_wo_nds",
        ],
        tables_to_check=[
            "market_table_reward_container",
            "market_chart_reward",
            "market_chart_potential_reward",
        ],
    )
    MARKET_ORDERS = StatisticsTestData(
        service=Service.MARKET,
        slug="market_reward",
        partner_rewards=["mmarketapprovedordersstatistics_partner_wo_nds"],
        turnovers=["mmarketcparsstatistics_all_wo_nds"],
        metrics=[
            "mmarketpartnerwidgetstatistics_widget_clicks",
            "mmarketapprovedordersstatistics_orders",
            "mmarketpartnerwidgetstatistics_widget_shows",
            "mmarketcreatedordersstatistics_orders",
        ],
        tables_to_check=[
            "market_table_orders_container",
            "market_chart_created_orders",
            "market_chart_approved_orders",
        ],
    )
    MARKET_EFFICIENCY = StatisticsTestData(
        service=Service.MARKET,
        slug="market_reward",
        metrics=[
            "mmarketpartnerwidgetstatistics_widget_clicks",
            "mmarketpartnerwidgetstatistics_widget_shows",
        ],
        analitics=["mmarketpartnerwidgetstatistics_ctr_market_widget"],
        tables_to_check=[
            "market_table_widget_efficiency",
            "market_chart_widget_efficiency",
        ],
    )
    MARKET_DETAILS = StatisticsTestData(
        service=Service.MARKET,
        slug="market_reward",
        partner_rewards=["mmarketapprovedordersstatistics_partner_wo_nds"],
        metrics=[
            "mmarketapprovedordersstatistics_orders",
        ],
        tables_to_check=["market_table_orders_container"],
    )
    TRAVEL = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        partner_rewards=[
            "default_fixed_partner_reward_metric",
            "partner_share_for_yndextravel_hotel_booking",
            "remuneration_for_traveltrains",
            "remuneration_for_travelair_tickets",
        ],
        turnovers=[
            "revenue_travelair_tickets",
            "revenue_traveltrains",
            "revenue_yndextravel_hotel_booking",
        ],
        tables_to_check=["travel_table_reward", "travel_chart_reward"],
    )
    TRAVEL_HOTEL = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=[
            "mtravelcreatedordershotel_visits",
            "mtravelapprovedordershotel_orders",
            "mtravelcreatedordershotel_partner_wo_nds",
            "mtravelcreatedordershotel_orders",
        ],
        turnovers=["revenue_yndextravel_hotel_booking"],
        tables_to_check=[
            "travel_table_hotel_container",
            "travel_chart_hotel_created",
            "travel_chart_hotel_approved",
        ],
    )
    TRAVEL_HOTEL_DETAILS = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=[
            "mtravelapprovedordershotel_orders",
            "mtravelcreatedordershotel_orders",
        ],
        tables_to_check=["travel_table_hotel_container"],
    )
    TRAVEL_TRAIN = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=[
            "mtravelcreatedorderstrain_visits",
            "mtravelapprovedorderstrain_orders",
            "mtravelcreatedorderstrain_partner_wo_nds",
            "mtravelcreatedorderstrain_orders",
        ],
        turnovers=["revenue_traveltrains"],
        tables_to_check=[
            "travel_table_train_container",
            "travel_chart_train_created",
            "travel_chart_train_approved",
        ],
    )
    TRAVEL_TRAIN_DETAILS = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=[
            "mtravelapprovedorderstrain_orders",
            "mtravelcreatedorderstrain_orders",
        ],
        tables_to_check=["travel_table_train_container"],
    )
    TRAVEL_AVIA = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=[
            "mtravelcreatedordersavia_visits",
            "mtravelapprovedordersavia_orders",
            "mtravelcreatedordersavia_partner_wo_nds",
            "mtravelcreatedordersavia_orders",
        ],
        turnovers=["revenue_travelair_tickets"],
        tables_to_check=[
            "travel_table_avia_container",
            "travel_chart_avia_created",
            "travel_chart_avia_approved",
        ],
    )
    TRAVEL_AVIA_DETAILS = StatisticsTestData(
        service=Service.TRAVEL,
        slug="travel_reward",
        metrics=["mtravelapprovedordersavia_orders", "mtravelcreatedordersavia_orders"],
        tables_to_check=["travel_table_avia_container"],
    )
    GAMES = StatisticsTestData(
        service=Service.GAMES,
        slug="games_reward",
        partner_rewards=[
            "default_fixed_partner_reward_metric",
            "partner_share_for_gamesactivation",
            "partner_share_for_games_ingame_purchases",
            "partner_share_for_games_advertising_and_ingame_purchases",
        ],
        turnovers=[
            "revenue_games_ingame_purchases",
            "revenue_games_advertising_and_ingame_purchases",
        ],
        tables_to_check=["games_table_reward", "games_chart_reward"],
    )
    TAXI = StatisticsTestData(
        service=Service.TAXI,
        slug="taxi_reward",
        partner_rewards=["for_taxi_installation_first_ride"],
        tables_to_check=["taxi_table_reward", "taxi_chart_reward"],
    )
    EDA = StatisticsTestData(
        service=Service.EDA,
        slug="eda_reward",
        partner_rewards=[
            "default_fixed_partner_reward_metric",
            "remuneration_for_first_restaurant_order",
            "remuneration_for_first_grocery_order_in_yandex_food",
        ],
        tables_to_check=["eda_table_reward", "eda_chart_reward"],
    )
    MARKET_FOR_RETAILERS = StatisticsTestData(
        service=Service.MARKET_FOR_RETAILERS,
        slug="market_for_retailers_reward",
        partner_rewards=["remuneration_for_referrals"],
        tables_to_check=[
            "market_for_retailers_table_reward",
            "market_for_retailers_chart_reward",
        ],
    )
    CORP_BROWSER = StatisticsTestData(
        service=Service.CORP_BROWSER,
        slug="corp_browser_reward",
        partner_rewards=[
            "remuneration_for_install_of_yandex_browser_for_organisations"
        ],
        tables_to_check=["corp_browser_table_reward", "corp_browser_chart_reward"],
    )
    BUSINESS = StatisticsTestData(
        service=Service.BUSINESS,
        slug="business_reward",
        metrics=["business_new_clients", "count_yandexbusiness_quarterly"],
        turnover=[
            "revenue_yandexbusiness_revenue",
            "turnover_for_business_new_clients",
        ],
        tables_to_check=[],
    )
    MARKET_FOR_BUSINESS = StatisticsTestData(
        service=Service.BUSINESS,
        slug="market_for_business_reward",
        turnover=[
            "revenue_yandexbusiness_revenue",
            "turnover_for_business_new_clients",
        ],
        tables_to_check=[],
    )


class Tables(Enum):
    MARKET = {
        "market_table_reward": TableInfo(
            label="Вознаграждение",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
                ColumnModel(
                    field="mmarketapprovedordersstatistics_partner_wo_nds",
                    label="Вознаграждение за подтвержденные заказы на Маркете",
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[24],
        ),
        "market_table_potential_reward": TableInfo(
            label="Потенц. вознаграждение",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mmarketcreatedordersstatistics_partner_wo_nds",
                    label="Потенциальное вознаграждение за созданные заказы",
                ),
            ],
            totals=[[TotalModel(mmarketcreatedordersstatistics_partner_wo_nds="")]],
            columns_to_check=[Columns.CREATED_ORDERS_REWARD],
            type_stats=[23],
        ),
        "market_chart_reward": GraphInfo(
            label="Вознаграждение",
            subtitle="Вознаграждение за товары, заказанные после перехода с вашей площадки. "
            "Через 14 дней после состоявшейся покупки заказ подтверждается, и мы начисляем вознаграждение.",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[24],
        ),
        "market_chart_potential_reward": GraphInfo(
            label="Потенциальное вознаграждение за созданные заказы",
            subtitle="Максимально возможное вознаграждение по всем созданным с вашей помощью заказам вне зависимости "
            "от их статуса. Через 14 дней после состоявшейся покупки заказ подтверждается, "
            "и мы начисляем вознаграждение.",
            options=OptionsModel(
                title=TitleModel(
                    text="Потенциальное вознаграждение за созданные заказы"
                ),
                series=[
                    SeriesModel(
                        name="Потенциальное вознаграждение за созданные заказы", data=[]
                    )
                ],
            ),
            columns_to_check=[Columns.CREATED_ORDERS_REWARD],
            type_stats=[23],
        ),
    }
    MARKET_ORDERS = {
        "market_table_approved_orders": TableInfo(
            label="Подтверждённые",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_order_id", label="№ заказа"),
                ColumnModel(
                    field="mmarketapprovedordersstatistics_orders",
                    label="Подтвержденные заказы",
                ),
                ColumnModel(
                    field="mmarketapprovedordersstatistics_partner_wo_nds",
                    label="Вознаграждение за подтвержденные заказы на Маркете",
                ),
            ],
            columns_to_check=[Columns.APPROVED_ORDERS, Columns.APPROVED_ORDERS_REWARD],
        ),
        "market_table_created_orders": TableInfo(
            label="Визиты на Маркет и Созданные заказы",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mmarketcreatedordersstatistics_orders",
                    label="Созданные заказы",
                ),
                ColumnModel(
                    field="mmarketwidgetvisitsstatistics_widget_visits",
                    label="Визиты на Маркет",
                ),
                ColumnModel(
                    field="mmarketcreatedordersstatistics_partner_wo_nds",
                    label="Потенциальное вознаграждение за созданные заказы",
                ),
            ],
            columns_to_check=[
                Columns.CREATED_ORDERS,
                Columns.WIDGET_VISITS,
                Columns.CREATED_ORDERS_REWARD,
            ],
        ),
        "market_chart_created_orders": GraphInfo(
            label="Визиты на Маркет и Созданные заказы",
            subtitle="Все заказы, созданные с вашей помощью, независимо от статуса и максимально возможное "
            "вознаграждение за них. Через 14 дней после состоявшейся покупки заказ подтверждается,"
            " и мы начисляем вознаграждение.",
            options=OptionsModel(
                title=TitleModel(text="Визиты на Маркет и Созданные заказы"),
                series=[
                    SeriesModel(name="Созданные заказы", data=[]),
                    SeriesModel(name="Визиты на Маркет", data=[]),
                    SeriesModel(
                        name="Потенциальное вознаграждение за созданные заказы", data=[]
                    ),
                ],
            ),
            columns_to_check=[
                Columns.CREATED_ORDERS,
                Columns.WIDGET_VISITS,
                Columns.CREATED_ORDERS_REWARD,
            ],
            type_stats=[23],
        ),
        "market_chart_approved_orders": GraphInfo(
            label="Оплачиваемые заказы на Маркете",
            subtite="Все подтвержденные заказы, созданные с вашей помощью, и вознаграждение за них. "
            "Через 14 дней после состоявшейся покупки заказ подтверждается, и мы начисляем вознаграждение.",
            options=OptionsModel(
                title=TitleModel(text="Оплачиваемые заказы на Маркете"),
                series=[
                    SeriesModel(name="Подтвержденные заказы", data=[]),
                    SeriesModel(
                        name="Вознаграждение за подтвержденные заказы на Маркете",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[Columns.APPROVED_ORDERS, Columns.APPROVED_ORDERS_REWARD],
            type_stats=[23],
        ),
    }
    MARKET_EFFICIENCY = {
        "market_table_widget_efficiency": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mmarketpartnerwidgetstatistics_widget_clicks",
                    label="Клики по виджетам Маркета",
                ),
                ColumnModel(
                    field="mmarketwidgetvisitsstatistics_widget_visits",
                    label="Визиты на Маркет",
                ),
                ColumnModel(
                    field="mmarketpartnerwidgetstatistics_widget_shows",
                    label="Показы виджетов Маркета",
                ),
                ColumnModel(
                    field="mmarketcreatedordersstatistics_orders",
                    label="Созданные заказы",
                ),
                ColumnModel(
                    field="mmarketpartnerwidgetstatistics_ctr_market_widget",
                    label="CTR виджетов Маркета",
                ),
            ],
            columns_to_check=[
                Columns.WIDGET_CLICKS,
                Columns.WIDGET_VISITS,
                Columns.WIDGET_SHOWS,
                Columns.CREATED_ORDERS,
                Columns.CTR_WIDGET,
            ],
        ),
        "market_chart_widget_efficiency": GraphInfo(
            label="Эффективность виджетов",
            subtitle="CTR, то есть доля кликов от показов виджетов, и конверсия в оплачиваемые клики и созданные "
            "заказы. В настройках графика можно включить показы виджетов, все клики по ним, сделанные с "
            "помощью виджетов переходы на Маркет, число оплачиваемых кликов и созданных заказов, а также "
            "CPM, eCPС и eCPA, рассчитанный исходя из потенциального вознаграждения по всем созданным "
            "заказам вне зависимости от их статуса.",
            options=OptionsModel(
                title=TitleModel(text="Эффективность виджетов"),
                series=[
                    SeriesModel(name="Показы виджетов Маркета", data=[]),
                    SeriesModel(name="Клики по виджетам Маркета", data=[]),
                    SeriesModel(name="Созданные заказы", data=[]),
                    SeriesModel(name="Визиты на Маркет", data=[]),
                    SeriesModel(name="CTR виджетов Маркета", data=[]),
                ],
            ),
            columns_to_check=[
                Columns.WIDGET_SHOWS,
                Columns.WIDGET_CLICKS,
                Columns.CREATED_ORDERS,
                Columns.WIDGET_VISITS,
                Columns.CTR_WIDGET,
            ],
            type_stats=[23],
        ),
    }
    MARKET_DETAILS = {
        "market_table_actual_orders": TableInfo(
            label="Детали созданных и подтверждённых заказов",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_order_id", label="№ заказа"),
                ColumnModel(
                    field="marketordersstatistics_all_wo_nds", label="Товарооборот"
                ),
                ColumnModel(
                    field="marketordersstatistics_partner_wo_nds_alt",
                    label="Потенциальное вознаграждение",
                ),
            ],
            columns_to_check=[Columns.ORDER_REWARD, Columns.ALT_ORDER_REWARD],
            type_stats=[25],
        ),
        "market_table_actual_approved_orders": TableInfo(
            label="Детали подтверждённых заказов",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_order_id", label="№ заказа"),
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
                ColumnModel(
                    field="marketordersstatistics_all_wo_nds", label="Товарооборот"
                ),
                ColumnModel(
                    field="marketordersstatistics_partner_wo_nds",
                    label="Вознаграждение",
                ),
            ],
            columns_to_check=[Columns.ORDER_REWARD, Columns.ALL_ORDER_REWARD],
            type_stats=[25],
        ),
    }
    TRAVEL = {
        "travel_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
                ColumnModel(
                    field="mtravelapprovedordershotel_partner_wo_nds",
                    label="Вознаграждение за подтвержденные бронирования",
                ),
                ColumnModel(
                    field="mtravelapprovedorderstrain_partner_wo_nds",
                    label="Вознаграждение за подтвержденные покупки ЖД-билетов",
                ),
                ColumnModel(
                    field="mtravelapprovedordersavia_partner_wo_nds",
                    label="Вознаграждение за подтвержденные покупки авиабилетов",
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_reward": GraphInfo(
            label="Вознаграждение",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[31, 32, 33],
        ),
    }
    TRAVEL_HOTEL = {
        "travel_table_hotel_approved": TableInfo(
            label="Подтвержденные бронирования",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_travel_country", label="Локация"),
                ColumnModel(
                    field="mtravelapprovedordershotel_orders",
                    label="Подтвержденные бронирования",
                ),
                ColumnModel(
                    field="mtravelapprovedordershotel_partner_wo_nds",
                    label="Вознаграждение за подтвержденные бронирования",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.APPROVED_HOTEL_ORDERS,
                Columns.APPROVED_HOTEL_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_table_hotel_created": TableInfo(
            label="Визиты и созданные бронирования",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_travel_country", label="Локация"),
                ColumnModel(
                    field="mtravelcreatedordershotel_visits",
                    label="Визиты (бронирования)",
                ),
                ColumnModel(
                    field="mtravelcreatedordershotel_orders",
                    label="Созданные бронирования",
                ),
                ColumnModel(
                    field="mtravelcreatedordershotel_conversion_visits_to_order",
                    label="Конверсия из визита в бронирование",
                ),
                ColumnModel(
                    field="mtravelcreatedordershotel_partner_wo_nds",
                    label="Потенциальное вознаграждение за созданные бронирования",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.HOTEL_VISITS_TO_ORDER,
                Columns.HOTEL_VISITS,
                Columns.CREATED_HOTEL_ORDERS,
                Columns.CREATED_HOTEL_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_hotel_created": GraphInfo(
            label="Визиты и созданные бронирования",
            options=OptionsModel(
                title=TitleModel(text="Визиты и созданные бронирования"),
                series=[
                    SeriesModel(name="Визиты (бронирования)", data=[]),
                    SeriesModel(name="Созданные бронирования", data=[]),
                    SeriesModel(
                        name="Потенциальное вознаграждение за созданные бронирования",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[
                Columns.HOTEL_VISITS,
                Columns.CREATED_HOTEL_ORDERS,
                Columns.CREATED_HOTEL_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_hotel_approved": GraphInfo(
            label="Подтвержденные бронирования",
            options=OptionsModel(
                title=TitleModel(text="Подтвержденные бронирования"),
                series=[
                    SeriesModel(name="Подтвержденные бронирования", data=[]),
                    SeriesModel(
                        name="Вознаграждение за подтвержденные бронирования", data=[]
                    ),
                ],
            ),
            columns_to_check=[
                Columns.APPROVED_HOTEL_ORDERS,
                Columns.APPROVED_HOTEL_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
    }
    TRAVEL_HOTEL_DETAILS = {
        "travel_table_hotel_details": TableInfo(
            label="Детали созданных и подтвержденных бронирований",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_simple_order_id", label="№ заказа"),
                ColumnModel(field="default_field_simple_country", label="Локация"),
                ColumnModel(
                    field="traveldetails_hotel_partner_wo_nds",
                    label="Вознаграждение партнёра",
                ),
                ColumnModel(
                    field="traveldetails_hotel_commission",
                    label="Вознаграждение партнёра с каждого бронирования",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.DETAILS_HOTEL_REWARD,
                Columns.DETAILS_HOTEL_COMMISSION,
            ],
            type_stats=[34],
        ),
    }
    TRAVEL_TRAIN = {
        "travel_table_train_approved": TableInfo(
            label="Подтвержденные покупки",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mtravelapprovedorderstrain_orders",
                    label="Подтвержденные покупки ЖД-билетов",
                ),
                ColumnModel(
                    field="mtravelapprovedorderstrain_partner_wo_nds",
                    label="Вознаграждение за подтвержденные покупки ЖД-билетов",
                ),
            ],
            totals=[],
            columns_to_check=[Columns.TRAIN_ORDERS, Columns.TRAIN_REWARD],
            type_stats=[31, 32, 33],
        ),
        "travel_table_train_created": TableInfo(
            label="Визиты и созданные покупки",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mtravelcreatedorderstrain_visits", label="Визиты (ЖД-билеты)"
                ),
                ColumnModel(
                    field="mtravelcreatedorderstrain_orders",
                    label="Созданные покупки ЖД-билетов",
                ),
                ColumnModel(
                    field="mtravelcreatedorderstrain_conversion_visits_to_order",
                    label="Конверсия из визита в покупку ЖД-билета",
                ),
                ColumnModel(
                    field="mtravelcreatedorderstrain_partner_wo_nds",
                    label="Потенциальное вознаграждение за созданные покупки ЖД-билетов",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.TRAIN_VISITS,
                Columns.CREATED_TRAIN_ORDERS,
                Columns.TRAIN_VISITS_TO_ORDER,
                Columns.CREATED_TRAIN_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_train_created": GraphInfo(
            label="Визиты и созданные покупки",
            options=OptionsModel(
                title=TitleModel(text="Визиты и созданные покупки"),
                series=[
                    SeriesModel(name="Визиты (ЖД-билеты)", data=[]),
                    SeriesModel(name="Созданные покупки ЖД-билетов", data=[]),
                    SeriesModel(
                        name="Потенциальное вознаграждение за созданные покупки ЖД-билетов",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[
                Columns.TRAIN_VISITS,
                Columns.CREATED_TRAIN_ORDERS,
                Columns.CREATED_TRAIN_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_train_approved": GraphInfo(
            label="Подтвержденные покупки",
            options=OptionsModel(
                title=TitleModel(text="Подтвержденные покупки"),
                series=[
                    SeriesModel(name="Подтвержденные покупки ЖД-билетов", data=[]),
                    SeriesModel(
                        name="Вознаграждение за подтвержденные покупки ЖД-билетов",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[Columns.TRAIN_ORDERS, Columns.TRAIN_REWARD],
            type_stats=[31, 32, 33],
        ),
    }
    TRAVEL_TRAIN_DETAILS = {
        "travel_table_train_details": TableInfo(
            label="Детали созданных и подтвержденных покупок",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_simple_order_id", label="№ заказа"),
                ColumnModel(
                    field="traveldetails_train_partner_wo_nds",
                    label="Вознаграждение партнёра",
                ),
                ColumnModel(
                    field="traveldetails_hotel_commission",
                    label="Вознаграждение партнёра с каждого бронирования",
                ),
            ],
            totals=[],
            columns_to_check=[Columns.TRAIN_DETAILS_REWARD],
            type_stats=[35],
        ),
    }
    TRAVEL_AVIA = {
        "travel_table_avia_approved": TableInfo(
            label="Подтвержденные покупки",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mtravelapprovedordersavia_orders",
                    label="Подтвержденные покупки авиабилетов",
                ),
                ColumnModel(
                    field="mtravelapprovedordersavia_partner_wo_nds",
                    label="Вознаграждение за подтвержденные покупки авиабилетов",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.APPROVED_AVIA_ORDERS,
                Columns.APPROVED_AVIA_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_table_avia_created": TableInfo(
            label="Визиты и созданные покупки",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="mtravelcreatedordersavia_visits", label="Визиты (авиабилеты)"
                ),
                ColumnModel(
                    field="mtravelcreatedordersavia_orders",
                    label="Созданные покупки авиабилетов",
                ),
                ColumnModel(
                    field="mtravelcreatedordersavia_conversion_visits_to_order",
                    label="Конверсия из визита в покупку авиабилета",
                ),
                ColumnModel(
                    field="mtravelcreatedordersavia_partner_wo_nds",
                    label="Потенциальное вознаграждение за созданные покупки авиабилетов",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.AVIA_VISITS,
                Columns.CREATED_AVIA_ORDERS,
                Columns.AVIA_VISITS_TO_ORDER,
                Columns.CREATED_AVIA_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_avia_approved": GraphInfo(
            label="Подтвержденные покупки",
            options=OptionsModel(
                title=TitleModel(text="Подтвержденные покупки"),
                series=[
                    SeriesModel(name="Подтвержденные покупки авиабилетов", data=[]),
                    SeriesModel(
                        name="Вознаграждение за подтвержденные покупки авиабилетов",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[
                Columns.APPROVED_AVIA_ORDERS,
                Columns.APPROVED_AVIA_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
        "travel_chart_avia_created": GraphInfo(
            label="Визиты и созданные покупки",
            options=OptionsModel(
                title=TitleModel(text="Визиты и созданные покупки"),
                series=[
                    SeriesModel(name="Визиты (авиабилеты)", data=[]),
                    SeriesModel(name="Созданные покупки авиабилетов", data=[]),
                    SeriesModel(
                        name="Потенциальное вознаграждение за созданные покупки авиабилетов",
                        data=[],
                    ),
                ],
            ),
            columns_to_check=[
                Columns.AVIA_VISITS,
                Columns.CREATED_AVIA_ORDERS,
                Columns.CREATED_AVIA_REWARD,
            ],
            type_stats=[31, 32, 33],
        ),
    }
    TRAVEL_AVIA_DETAILS = {
        "travel_table_avia_details": TableInfo(
            label="Детали созданных и подтвержденных покупок",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(field="default_field_simple_order_id", label="№ заказа"),
                ColumnModel(
                    field="traveldetails_avia_partner_wo_nds",
                    label="Вознаграждение партнёра",
                ),
                ColumnModel(
                    field="traveldetails_hotel_commission",
                    label="Вознаграждение партнёра с каждого бронирования",
                ),
            ],
            totals=[],
            columns_to_check=[
                Columns.AVIA_DETAILS_REWARD,
                Columns.DETAILS_HOTEL_COMMISSION,
            ],
            type_stats=[36],
        ),
    }
    GAMES = {
        "games_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
                ColumnModel(
                    field="partner_share_for_games_advertising_and_ingame_purchases",
                    label="Вознаграждение за Игры. Реклама",
                ),
                ColumnModel(
                    field="partner_share_for_games_ingame_purchases",
                    label="Вознаграждение за Игры. Покупки",
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1041303, 1041309],
        ),
        "games_chart_reward": GraphInfo(
            label="Вознаграждение",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1041303, 1041309],
        ),
    }
    TAXI = {
        "taxi_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
                ColumnModel(
                    field="for_taxi_installation_first_ride",
                    label="Вознаграждение за приложение Яндекс Go. Первая поездка",
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[100110],
        ),
        "taxi_chart_reward": GraphInfo(
            label="Вознаграждение",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[100110],
        ),
    }
    EDA = {
        "eda_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="remuneration_for_first_restaurant_order",
                    label="Вознаграждение за первый заказ в ресторане в Яндекс Еда",
                ),
                ColumnModel(
                    field="remuneration_for_first_grocery_order_in_yandex_food",
                    label="Вознаграждение за первый заказ в магазине в Яндекс Еда",
                ),
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1247232],
        ),
        "eda_chart_reward": GraphInfo(
            label="Вознаграждение",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1247232],
        ),
    }
    MARKET_FOR_RETAILERS = {
        "market_for_retailers_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="remuneration_for_referrals",
                    label="Вознаграждение за рефералов (Я.Маркет для продавцов )",
                ),
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1041329],
        ),
        "market_for_retailers_chart_reward": GraphInfo(
            label="Вознаграждение",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[1041329],
        ),
    }
    CORP_BROWSER = {
        "corp_browser_table_reward": TableInfo(
            label="Детализация",
            columns=[
                *DEFAULT_COLUMNS,
                ColumnModel(
                    field="remuneration_for_install_of_yandex_browser_for_organisations",
                    label="Вознаграждение за квалифицированные установки",
                ),
                ColumnModel(
                    field="default_fixed_partner_reward_metric", label="Вознаграждение"
                ),
            ],
            totals=[[TotalModel(default_fixed_partner_reward_metric="")]],
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[100140],
        ),
        "corp_browser_chart_reward": GraphInfo(
            label="Вознаграждение за установки",
            options=OptionsModel(
                title=TitleModel(text="Вознаграждение за установки"),
                series=[SeriesModel(name="Вознаграждение", data=[])],
            ),
            columns_to_check=[Columns.DEFAULT_PARTNER_REWARD],
            type_stats=[100140],
        ),
    }

    @classmethod
    def get_table_data_by_name(cls, name: str):
        return next(table for table in cls if table.name == name)


DETAILS_TABLE_MAPPING = {
    "market_table_actual_orders": "market_actual_orders_view_new",
    "market_table_actual_approved_orders": "market_actual_orders_view_new",
    "travel_table_hotel_details": "travel_details_view",
    "travel_table_train_details": "travel_details_view",
    "travel_table_avia_details": "travel_details_view",
}

TABLE_CHART_MAPPING = {
    "market_table_reward": "market_chart_reward",
    "market_table_potential_reward": "market_chart_potential_reward",
    "travel_table_reward": "travel_chart_reward",
    "games_table_reward": "games_chart_reward",
    "taxi_table_reward": "taxi_chart_reward",
    "eda_table_reward": "eda_chart_reward",
    "market_for_retailers_table_reward": "market_for_retailers_chart_reward",
    "corp_browser_table_reward": "corp_browser_chart_reward",
    "market_table_widget_efficiency": "market_chart_widget_efficiency",
    "market_table_approved_orders": "market_chart_approved_orders",
    "market_table_created_orders": "market_chart_created_orders",
    "travel_table_hotel_approved": "travel_chart_hotel_approved",
    "travel_table_hotel_created": "travel_chart_hotel_created",
    "travel_table_train_created": "travel_chart_train_created",
    "travel_table_train_approved": "travel_chart_train_approved",
    "travel_table_avia_approved": "travel_chart_avia_approved",
    "travel_table_avia_created": "travel_chart_avia_created",
}

COLUMNS_SERIES_MAPPING = {
    Columns.WIDGET_SHOWS: "Показы виджетов Маркета",
    Columns.WIDGET_CLICKS: "Клики по виджетам Маркета",
    Columns.CREATED_ORDERS: "Созданные заказы",
    Columns.WIDGET_VISITS: "Визиты на Маркет",
    Columns.CTR_WIDGET: "CTR виджетов Маркета",
    Columns.APPROVED_ORDERS: "Подтвержденные заказы",
    Columns.APPROVED_ORDERS_REWARD: "Вознаграждение за подтвержденные заказы на Маркете",
    Columns.CREATED_ORDERS_REWARD: "Потенциальное вознаграждение за созданные заказы",
    Columns.APPROVED_HOTEL_ORDERS: "Подтвержденные бронирования",
    Columns.APPROVED_HOTEL_REWARD: "Вознаграждение за подтвержденные бронирования",
    Columns.HOTEL_VISITS: "Визиты (бронирования)",
    Columns.CREATED_HOTEL_ORDERS: "Созданные бронирования",
    Columns.CREATED_HOTEL_REWARD: "Потенциальное вознаграждение за созданные бронирования",
    Columns.TRAIN_ORDERS: "Подтвержденные покупки ЖД-билетов",
    Columns.TRAIN_REWARD: "Вознаграждение за подтвержденные покупки ЖД-билетов",
    Columns.TRAIN_VISITS: "Визиты (ЖД-билеты)",
    Columns.CREATED_TRAIN_ORDERS: "Созданные покупки ЖД-билетов",
    Columns.CREATED_TRAIN_REWARD: "Потенциальное вознаграждение за созданные покупки ЖД-билетов",
    Columns.APPROVED_AVIA_ORDERS: "Подтвержденные покупки авиабилетов",
    Columns.APPROVED_AVIA_REWARD: "Вознаграждение за подтвержденные покупки авиабилетов",
    Columns.AVIA_VISITS: "Визиты (авиабилеты)",
    Columns.CREATED_AVIA_ORDERS: "Созданные покупки авиабилетов",
    Columns.CREATED_AVIA_REWARD: "Потенциальное вознаграждение за созданные покупки авиабилетов",
}
