import allure
import pytest

from common.admin.notifications.constants import NotificationType
from common.admin.notifications.helpers import Notifications


@allure.id(829051)
@allure.title("Проверка создания уведомлений для пользователей")
@pytest.mark.smoke
@pytest.mark.parametrize("users_count", [1, 3, 10])
@pytest.mark.parametrize(
    "notification_type",
    [NotificationType.PROMO, NotificationType.RING, NotificationType.TOP],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_create_notifications(
    get_active_di_users, get_admin_client, users_count, notification_type, lang
):
    dev_client, users = get_active_di_users
    notifications = Notifications(api_client=get_admin_client, lang=lang)
    expected_notification = notifications.create_notification(
        logins=users, notification_type=notification_type
    )
    for user in users:
        Notifications(
            api_client=dev_client, fake_login=user, lang=lang
        ).check_notification_created(expected_notification=expected_notification)
    notifications.check_notification_created_in_db(
        expected_notification=expected_notification
    )


@allure.id(829052)
@allure.title("Проверка создания уведомлений со ссылкой")
@pytest.mark.smoke
@pytest.mark.parametrize("users_count", [2])
@pytest.mark.parametrize(
    "notification_type", [NotificationType.PROMO, NotificationType.RING]
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_create_notification_with_link(
    get_active_di_users, get_admin_client, users_count, notification_type, lang
):
    dev_client, users = get_active_di_users
    notifications = Notifications(api_client=get_admin_client, lang=lang)
    expected_notification = notifications.create_notification(
        logins=users, notification_type=notification_type, with_link=True
    )
    for user in users:
        Notifications(
            api_client=dev_client, fake_login=user, lang=lang
        ).check_notification_created(expected_notification=expected_notification)
    notifications.check_notification_created_in_db(
        expected_notification=expected_notification
    )


@allure.id(829056)
@allure.title("Проверка закрытия уведомлений пользователем")
@pytest.mark.smoke
@pytest.mark.parametrize("users_count", [1])
@pytest.mark.parametrize(
    "notification_type",
    [NotificationType.PROMO, NotificationType.RING, NotificationType.TOP],
)
def test_notifications_close(
    get_active_di_users, get_admin_client, users_count, notification_type
):
    dev_client, users = get_active_di_users
    expected_notification = Notifications(
        api_client=get_admin_client
    ).create_notification(logins=users, notification_type=notification_type)
    dev_notifications = Notifications(api_client=dev_client, fake_login=users[0])
    dev_notifications.close_notification(expected_notification=expected_notification)
    dev_notifications.check_notification_closed(
        expected_notification=expected_notification
    )


@allure.id(829054)
@allure.title("Проверка прочтения уведомлений пользователем")
@pytest.mark.smoke
@pytest.mark.parametrize("users_count", [1])
@pytest.mark.parametrize(
    "notification_type",
    [NotificationType.PROMO, NotificationType.RING, NotificationType.TOP],
)
def test_notifications_switch_read(
    get_active_di_users, get_admin_client, users_count, notification_type
):
    dev_client, users = get_active_di_users
    expected_notification = Notifications(
        api_client=get_admin_client
    ).create_notification(logins=users, notification_type=notification_type)
    dev_notifications = Notifications(api_client=dev_client, fake_login=users[0])
    dev_notifications.switch_read(expected_notification=expected_notification)
    dev_notifications.check_notification_switch_read(
        expected_notification=expected_notification
    )
    dev_notifications.close_notification(expected_notification=expected_notification)
    dev_notifications.check_notification_closed(
        expected_notification=expected_notification
    )


@allure.id(829055)
@allure.title("Проверка прочтения всех уведомлений пользователем")
@pytest.mark.smoke
@pytest.mark.parametrize("users_count", [1])
@pytest.mark.parametrize(
    "notification_type",
    [NotificationType.PROMO, NotificationType.RING, NotificationType.TOP],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_notifications_switch_all_read(
    get_active_di_users, get_admin_client, users_count, notification_type, lang
):
    dev_client, users = get_active_di_users
    expected_notifications = Notifications(
        api_client=get_admin_client, lang=lang
    ).create_notifications(logins=users, notification_type=notification_type, count=3)
    dev_notifications = Notifications(
        api_client=dev_client, fake_login=users[0], lang=lang
    )
    dev_notifications.switch_read(notification_type=notification_type)
    for expected_notification in expected_notifications:
        dev_notifications.check_notification_switch_read(
            expected_notification=expected_notification
        )


@allure.id(829053)
@allure.title("Проверка получения непрочитанных уведомлений")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "notification_type",
    [NotificationType.PROMO, NotificationType.RING, NotificationType.TOP],
)
@pytest.mark.parametrize("users_count", [1])
def test_get_unread_notifications(
    get_active_di_users, get_admin_client, users_count, notification_type
):
    dev_client, users = get_active_di_users
    Notifications(api_client=get_admin_client).create_notifications(
        logins=users, notification_type=notification_type, count=3
    )
    dev_notifications = Notifications(api_client=dev_client, fake_login=users[0])
    dev_notifications.check_unread_notifications()
