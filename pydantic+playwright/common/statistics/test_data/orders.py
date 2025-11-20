from common.statistics.models import (
    HistoryModel,
    StatusModel,
)

MULTI_ORDER_DESCRIPTION = "Является частью составного заказа"
FIRST_ORDER = (
    "Пользователь сделал заказ впервые. От этого зависит сумма выплат. "
    "Вознаграждение будет начислено через 14 дней после доставки, если пользователь не оформит возврат."
)
SECOND_ORDER = (
    "Пользователь сделал повторный заказ. От этого зависит сумма выплат. "
    "Вознаграждение будет начислено через 14 дней после доставки, если пользователь не оформит возврат."
)
ORDERS_STATUSES = {
    0: StatusModel(
        current="processing",
        history=[
            HistoryModel(slug="processing", text="Обрабатывается", enabled=True),
            HistoryModel(slug="delivered", text="Доставлен", enabled=False),
            HistoryModel(
                slug="approved",
                text="Подтверждён, вознаграждение начислено",
                enabled=False,
            ),
        ],
    ),
    4: StatusModel(
        current="delivered",
        history=[
            HistoryModel(slug="processing", text="Обрабатывается", enabled=True),
            HistoryModel(slug="delivered", text="Доставлен", enabled=True),
            HistoryModel(
                slug="approved",
                text="Подтверждён, вознаграждение начислено",
                enabled=False,
            ),
        ],
    ),
    2: StatusModel(
        current="blocked",
        history=[
            HistoryModel(slug="processing", text="Обрабатывается", enabled=True),
            HistoryModel(
                slug="blocked", text="Вознаграждение заблокировано", enabled=True
            ),
        ],
    ),
    1: StatusModel(
        current="approved",
        history=[
            HistoryModel(slug="processing", text="Обрабатывается", enabled=True),
            HistoryModel(slug="delivered", text="Доставлен", enabled=True),
            HistoryModel(
                slug="approved",
                text="Подтверждён, вознаграждение начислено",
                enabled=True,
            ),
        ],
    ),
}

HOTEL_ORDERS_STATUSES = {
    1: StatusModel(
        current="created",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="check_in", text="Check in", enabled=False),
            HistoryModel(slug="check_out", text="Check out", enabled=False),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=False),
        ],
    ),
    0: StatusModel(
        current="check_in",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="check_in", text="Check in", enabled=True),
            HistoryModel(slug="check_out", text="Check out", enabled=False),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=False),
        ],
    ),
    4: StatusModel(
        current="check_out",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="check_in", text="Check in", enabled=True),
            HistoryModel(slug="check_out", text="Check out", enabled=True),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=False),
        ],
    ),
    2: StatusModel(
        current="confirmed",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="check_in", text="Check in", enabled=True),
            HistoryModel(slug="check_out", text="Check out", enabled=True),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=True),
        ],
    ),
    3: StatusModel(
        current="cancelled",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="cancelled", text="Отменён", enabled=True),
        ],
    ),
}

TRAIN_ORDERS_STATUSES = {
    1: StatusModel(
        current="created",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=False),
        ],
    ),
    2: StatusModel(
        current="confirmed",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=True),
        ],
    ),
    3: StatusModel(
        current="cancelled",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="cancelled", text="Отменён", enabled=True),
        ],
    ),
}

AVIA_ORDERS_STATUSES = {
    1: StatusModel(
        current="created",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="confirmed", text="Подтверждён", enabled=False),
        ],
    ),
    3: StatusModel(
        current="cancelled",
        history=[
            HistoryModel(slug="created", text="Создано и оплачено", enabled=True),
            HistoryModel(slug="cancelled", text="Отменён", enabled=True),
        ],
    ),
}

ORDER_CONTENT_DESCRIPTION = {
    0: "Сумма вознаграждения зависит от типа покупателя и категорий товаров в заказе.",
    1: "Сумма вознаграждения зависит от типа покупателя и категорий товаров в заказе.",
    2: "Никакого вознаграждения не выплачивается.",
    4: "Сумма вознаграждения зависит от типа покупателя и категорий товаров в заказе.",
}
