from typing import Any

from common.common.utills import generate_random_string
from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class NotificationInfo(BaseModel):
    id: StrictInt | None
    place: StrictStr | None
    place_id: StrictInt | None
    title: StrictStr | None
    message: StrictStr | list | None


class ParamsModel(BaseModel):
    type: StrictStr
    href: StrictStr
    value: StrictStr


class CreateNotificationModel(BaseModel):
    logins: list[StrictStr]
    notification_type: StrictInt
    title_ru: StrictStr | None
    title_en: StrictStr | None
    message_ru: StrictStr | None
    message_en: StrictStr | None
    params: dict[str, ParamsModel]


class NotificationsDBModel(BaseModel):
    id: StrictInt
    notification_type_id: StrictInt
    notification_site_id: StrictInt
    dynamic_params: dict[str, Any]
    is_read: bool
    is_deleted: bool


class NotificationModel(BaseModel):
    id: StrictInt
    title: StrictStr
    text: StrictStr
    date: StrictStr
    is_read: bool
    is_promo: bool
    view: StrictStr
    place: StrictStr
    content_type: StrictStr
    text_params: dict
    options: dict
    buttons: list


class NotificationsModel(BaseModel):
    notifications: list[NotificationModel]


class NotificationsResponse(BaseModel):
    data: NotificationsModel


class UnreadNotifications(BaseModel):
    all: StrictInt
    unread: StrictInt


class UnreadNotificationTypes(BaseModel):
    corner: UnreadNotifications | None
    ring: UnreadNotifications | None
    header: UnreadNotifications | None


class UnreadResponse(BaseModel):
    data: UnreadNotificationTypes


def build_create_notification_request_body(
    logins: list[str], notification_type, *, with_link: bool = False
) -> CreateNotificationModel:
    params = (
        {
            generate_random_string(): ParamsModel(
                type="link",
                href=generate_random_string(),
                value=generate_random_string(),
            )
        }
        if with_link
        else {}
    )
    message_ru = generate_random_string(length=30)
    message_en = generate_random_string(length=30)
    if params:
        param = next(iter(params.keys()))
        message_ru = message_ru + " {" + param + "}"
        message_en = message_en + " {" + param + "}"
    return CreateNotificationModel(
        logins=logins,
        notification_type=notification_type.value.id,
        title_ru=generate_random_string(length=10),
        title_en=generate_random_string(length=10),
        message_ru=message_ru,
        message_en=message_en,
        params=params,
    )
