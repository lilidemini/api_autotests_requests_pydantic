class RingNotificationsTestData:
    def __init__(self, lang: str):
        self.i18n = {
            "ru": {
                "title": "Уведомления",
                "hide_read": "Скрыть прочитанные",
                "show_read": "Показать прочитанные",
                "mark_all_as_read": "Отметить все как прочитанные",
                "mark_as_read": "Отметить как прочитанное",
                "mark_as_not_read": "Отметить как непрочитанное",
                "no_notifications": [
                    "Нет уведомлений для показа",
                    "Нет уведомлений от Яндекса для показа",
                ],
            },
            "en": {
                "title": "Notifications",
                "hide_read": "Hide read messages",
                "show_read": "Show read messages",
                "mark_all_as_read": "Mark all as read",
                "mark_as_read": "Mark as read",
                "mark_as_not_read": "Mark as unread",
                "no_notifications": [
                    "No notifications to show",
                    "No Yandex notifications to show",
                ],
            },
        }[lang.lower()]
