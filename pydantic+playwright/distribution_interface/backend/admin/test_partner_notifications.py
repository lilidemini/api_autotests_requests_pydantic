import allure
import pytest

from common.admin.notifications.helpers import Notifications
from common.admin.notifications.test_data import NotificationsTestData
from common.services.test_data import Service
from flaky import flaky


@allure.id(830280)
@allure.title("Проверка уведомлений о модерации площадки")
@pytest.mark.smoke
@pytest.mark.parametrize("service", Service.get_actual_services())
@flaky(max_runs=2)
def test_check_moderation_notifications(get_user_to_check_notifications, service):
    api_client, user = get_user_to_check_notifications
    Notifications(api_client=api_client, fake_login=user).check_existing_notifications(
        notifications=NotificationsTestData.get_moderation_notifications()
    )
