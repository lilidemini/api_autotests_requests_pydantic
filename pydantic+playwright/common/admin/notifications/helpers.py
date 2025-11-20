from datetime import datetime
from enum import Enum
from typing import Any

import allure

from common.admin.notifications.constants import NotificationType
from common.admin.notifications.models import (
    CreateNotificationModel,
    NotificationModel,
    NotificationsDBModel,
    NotificationsResponse,
    UnreadNotifications,
    UnreadNotificationTypes,
    UnreadResponse,
    build_create_notification_request_body,
)
from common.admin.notifications.test_data import (
    NotificationStatus,
    NotificationsTestData,
)
from common.common.api_client import ApiClient
from common.common.base_enums import Site
from common.common.db_client import DbClient
from common.common.utills import format_place_name
from common.pg_queries.queries import AdminQueries
from common.places.helpers import Places
from common.places.models import PlacesStructure
from config import conf
from psycopg2.extras import RealDictCursor


class NotificationEndpoints(Enum):
    CREATE = "/tools/notifications/create_some_notifies/"
    NOTIFICATIONS = "/notifications/notifications/get_notifications/"
    CLOSE_PROMO = "/notifications/notifications/{id}/close_promo/"
    FULL_CLOSE_PROMO = "/notifications/notifications/{id}/full_close_promo/"
    GET_UNREAD = "/notifications/notifications/get_unread/"
    SWITCH_READ_MARK = "/notifications/notifications/switch_read/"


class Notifications:
    def __init__(
        self, api_client: ApiClient, fake_login: str | None = None, lang: str = "ru"
    ):
        self.api = api_client
        self.fake_login = fake_login or conf.users.administrator.login
        self.lang = lang
        self.api.base_url = conf.backend_url
        self.additional_params = dict(
            session_id=f"fakesession:{self.fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение всех уведомлений пользователя")
    def get_notifications(self) -> list[NotificationModel]:
        return NotificationsResponse(
            **self.api.get(
                path=NotificationEndpoints.NOTIFICATIONS.value,
                headers=self.get_headers,
                additional_params=self.additional_params | {"data": {}},
            ).json()
        ).data.notifications

    @allure.step("Создание уведомления для пользователей")
    def create_notification(
        self,
        logins: list[str],
        notification_type: NotificationType,
        *,
        with_link: bool = False,
    ) -> CreateNotificationModel:
        body = build_create_notification_request_body(
            logins=logins, notification_type=notification_type, with_link=with_link
        )
        self.api.post(
            path=NotificationEndpoints.CREATE.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
        )
        return body

    @allure.step("Создание нескольких уведомлений")
    def create_notifications(
        self,
        logins: list[str],
        notification_type: NotificationType,
        count: int,
        *,
        with_link: bool = False,
    ) -> list[CreateNotificationModel]:
        return [
            self.create_notification(
                logins=logins, notification_type=notification_type, with_link=with_link
            )
            for _ in range(count)
        ]

    @allure.step("Закрыть уведомление")
    def close_notification(self, expected_notification: CreateNotificationModel):
        actual_notification_id = self.get_users_notification(
            expected_notification=expected_notification
        ).id
        self.api.post(
            path=NotificationEndpoints.CLOSE_PROMO.value.format(
                id=actual_notification_id
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
        )

    @allure.step("Прочитать уведомление")
    def switch_read(
        self,
        expected_notification: CreateNotificationModel | None = None,
        notification_type: NotificationType | None = None,
        *,
        as_read: bool = True,
    ):
        body = {"as_read": as_read}
        if expected_notification:
            actual_notification = self.get_users_notification(
                expected_notification=expected_notification
            )
            body["ids"] = [actual_notification.id]
        else:
            body["place"] = notification_type.value.place
        self.api.post(
            path=NotificationEndpoints.SWITCH_READ_MARK.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body,
        )

    @allure.step("Получение непрочитанных уведомлений")
    def get_unread_notifications(self) -> UnreadNotificationTypes:
        return UnreadResponse(
            **self.api.get(
                path=NotificationEndpoints.GET_UNREAD.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data

    @staticmethod
    @allure.step("Получение всех уведомлений пользователя")
    def get_notifications_from_db(login: str) -> list[NotificationsDBModel]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            notifications = db.select_all(
                query=AdminQueries.USER_NOTIFICATIONS.get_query(login=login)
            )
        return [NotificationsDBModel(**notification) for notification in notifications]

    @allure.step("Получение уведомления пользователя")
    def get_users_notification_from_db(
        self, login: str, expected_notification: CreateNotificationModel
    ) -> NotificationsDBModel:
        actual_notification = [
            notification
            for notification in self.get_notifications_from_db(login=login)
            if notification.notification_type_id
            == expected_notification.notification_type
            and notification.dynamic_params.get("title_ru")
            == expected_notification.title_ru
        ]
        assert actual_notification, "Уведомление не найдено"
        assert len(actual_notification) == 1, "Создано несколько одинаковых уведомлений"
        return next(iter(actual_notification))

    @allure.step("Получение уведомления")
    def get_notification(
        self, expected_notification: CreateNotificationModel
    ) -> NotificationModel | list:
        actual_notification = [
            notification
            for notification in self.get_notifications()
            if notification.title
            == expected_notification.__getattribute__(f"title_{self.lang}")
        ]
        if actual_notification:
            assert (
                len(actual_notification) == 1
            ), "Создано несколько одинаковых уведомлений"
            return next(iter(actual_notification))
        return []

    @allure.step("Получение уведомления пользователя")
    def get_users_notification(
        self, expected_notification: CreateNotificationModel
    ) -> NotificationModel:
        actual_notification = self.get_notification(
            expected_notification=expected_notification
        )
        assert actual_notification, "Уведомление не найдено"
        return actual_notification

    @allure.step("Проверка создания записи об уведомлении в БД")
    def check_notification_created_in_db(
        self, expected_notification: CreateNotificationModel
    ):
        for login in expected_notification.logins:
            actual_notification = self.get_users_notification_from_db(
                login=login, expected_notification=expected_notification
            )
            assert actual_notification.notification_site_id == 1, "Неверный id сайта"
            assert (
                actual_notification.notification_type_id
                == expected_notification.notification_type
            ), "Неверный тип уведомления"
            assert not actual_notification.is_read, "Уведомление прочитано"
            assert not actual_notification.is_deleted, "Уведомление удалено"
            assert (
                actual_notification.dynamic_params.get("title_en")
                == expected_notification.title_en
            ), "Неверный заголовок на английском"
            assert (
                actual_notification.dynamic_params.get("message_ru")
                == expected_notification.message_ru
            ), "Неверное сообщение на русском"
            assert (
                actual_notification.dynamic_params.get("message_en")
                == expected_notification.message_en
            ), "Неверное сообщение на английском"
            if expected_notification.params:
                for name, value in expected_notification.params.items():
                    assert (
                        actual_notification.dynamic_params.get(name) == value.dict()
                    ), "Дополнительный параметр не равен ожидаемому"

    @allure.step("Проверка создания уведомлении")
    def check_notification_created(
        self, expected_notification: CreateNotificationModel
    ):
        actual_notification = self.get_users_notification(
            expected_notification=expected_notification
        )
        assert (
            actual_notification.place
            == NotificationType.get_type_by_id(
                _id=expected_notification.notification_type
            ).value.place
        ), "Неверный тип уведомления"
        assert not actual_notification.is_read, "Уведомление прочитано"
        assert not actual_notification.is_promo, "Уведомление удалено"
        assert actual_notification.date == datetime.now().strftime(
            "%d.%m.%Y"
        ), "Неверная дата"
        assert (
            actual_notification.content_type == "common_notification"
        ), "Неверный тип контента"
        assert actual_notification.title == expected_notification.__getattribute__(
            f"title_{self.lang}"
        ), "Неверный заголовок"
        assert actual_notification.text == expected_notification.__getattribute__(
            f"message_{self.lang}"
        ), "Неверное сообщение"
        assert actual_notification.view == "default"
        if expected_notification.params:
            for name, value in expected_notification.params.items():
                assert (
                    actual_notification.text_params.get(name) == value.dict()
                ), "Дополнительный параметр не равен ожидаемому"

    @allure.step("Проверка, что уведомление закрыто")
    def check_notification_closed(self, expected_notification: CreateNotificationModel):
        for login in expected_notification.logins:
            actual_notification = self.get_notification(
                expected_notification=expected_notification
            )
            assert not actual_notification, "Уведомление не закрыто"
            db_actual_notification = self.get_users_notification_from_db(
                login=login, expected_notification=expected_notification
            )
            assert db_actual_notification.is_read, "Уведомление не прочитано"
            assert db_actual_notification.is_deleted, "Уведомление не удалено"

    @allure.step("Проверка, что уведомление прочитано")
    def check_notification_switch_read(
        self, expected_notification: CreateNotificationModel
    ):
        for login in expected_notification.logins:
            actual_notification = self.get_notification(
                expected_notification=expected_notification
            )
            assert actual_notification, "Уведомление не найдено"
            assert actual_notification.is_read, "Уведомление не прочитано"
            db_actual_notification = self.get_users_notification_from_db(
                login=login, expected_notification=expected_notification
            )
            assert db_actual_notification.is_read, "Уведомление не прочитано"
            assert not db_actual_notification.is_deleted, "Уведомление удалено"

    @allure.step("Проверка получения непрочитанных уведомлений")
    def check_unread_notifications(self):
        notifications_from_db = self.get_notifications_from_db(login=self.fake_login)
        corner = self._prepare_unread_notifications(
            notifications_from_db, notification_type=NotificationType.PROMO
        )
        ring = self._prepare_unread_notifications(
            notifications_from_db, notification_type=NotificationType.RING
        )
        header = self._prepare_unread_notifications(
            notifications_from_db, notification_type=NotificationType.TOP
        )
        assert self.get_unread_notifications() == UnreadNotificationTypes(
            corner=corner, ring=ring, header=header
        ), "Количество непрочитанных уведомлений не равно ожидаемому"

    @allure.step("Проверка уведомлений существующего пользователя")
    def check_existing_notifications(self, notifications: list[NotificationsTestData]):
        notifications_from_db = self.get_notifications_from_db(login=self.fake_login)
        places_info = Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_di_places_info()
        for notification in notifications:
            self.check_existing_notification(
                notification=notification,
                notifications_from_db=notifications_from_db,
                places_info=places_info,
            )

    @allure.step("Проверка уведомления существующего пользователя")
    def check_existing_notification(
        self,
        notification: NotificationsTestData,
        notifications_from_db: list,
        places_info: list[PlacesStructure],
    ):
        actual_notifications = self._get_notification_by_id(
            notifications_from_db, notification
        )
        if notification in NotificationsTestData.get_base_notifications():
            assert (
                actual_notifications
            ), f"Уведомление '{notification.value.title}' не найдено"
        elif notification in NotificationsTestData.get_moderation_notifications():
            for place_info in places_info:
                status = next(iter(place_info.programs.values())).status.slug
                if (
                    notification == NotificationsTestData.FINISH_MODERATION
                    and status != NotificationStatus.AGREEMENT_CONCLUDED.value
                ) or (
                    notification == NotificationsTestData.REJECTED_MODERATION
                    and status != NotificationStatus.REJECTED.value
                ):
                    continue
                actual_notification = self._get_notification_by_place_name(
                    actual_notifications=actual_notifications,
                    place_info=place_info,
                )
                assert actual_notification, "Динамический параметр не указан"
        else:
            actual_notifications = self._get_notification_by_title(
                actual_notifications=notifications_from_db,
                expected_notification=notification,
            )
            assert (
                actual_notifications.notification_type_id == notification.value.id
            ), "Идентификатор уведомления не равен ожидаемому"
            for message in notification.value.message:
                assert message in actual_notifications.dynamic_params.get(
                    "message"
                ), "Сообщение не найдено"

    @staticmethod
    def _get_notification_by_id(
        actual_notifications: list[NotificationsDBModel],
        expected_notification: NotificationsTestData,
    ) -> list[NotificationsDBModel]:
        return [
            notification
            for notification in actual_notifications
            if notification.notification_type_id == expected_notification.value.id
        ]

    @staticmethod
    def _get_notification_by_title(
        actual_notifications: list[NotificationsDBModel],
        expected_notification: NotificationsTestData,
    ) -> NotificationsDBModel:
        act_notification = [
            notification
            for notification in actual_notifications
            if notification.dynamic_params.get("title")
            == expected_notification.value.title
        ]
        assert act_notification, "Уведомление не найдено"
        return next(iter(act_notification))

    @staticmethod
    def _get_notification_by_place_name(
        actual_notifications: list[NotificationsDBModel], place_info: PlacesStructure
    ) -> list[NotificationsDBModel]:
        place_names = [format_place_name(name=place_info.name), place_info.link]
        return [
            notify
            for notify in actual_notifications
            if any(
                name in format_place_name(notify.dynamic_params["place_name"])
                for name in place_names
            )
        ]

    def _prepare_unread_notifications(
        self, notifications_from_db, notification_type: NotificationType
    ) -> UnreadNotifications | None:
        type_ids = self._get_notifications_types(notification_type=notification_type)
        _all = list(
            filter(
                lambda notification: notification.notification_type_id in type_ids
                and not notification.is_deleted
                and notification.notification_site_id != Site.PB.value,
                notifications_from_db,
            )
        )
        unread = list(filter(lambda notification: not notification.is_read, _all))
        return UnreadNotifications(all=len(_all), unread=len(unread)) if _all else None

    @staticmethod
    def _get_notifications_types(notification_type: NotificationType) -> list:
        with DbClient() as db:
            return db.get_list(
                query=AdminQueries.NOTIFICATION_TYPES.get_query(
                    place_id=notification_type.value.place_id
                )
            )
