from enum import Enum

from common.admin.notifications.models import NotificationInfo


class NotificationStatus(Enum):
    REJECTED = "rejected"
    AGREEMENT_CONCLUDED = "agreement_is_concluded"


class NotificationsTestData(Enum):
    DESKTOP_VIEW = NotificationInfo(
        id=6,
        title="Дистрибуция в вашем мобильном",
        message=[
            "Теперь все функции личного кабинета у вас в кармане!",
            "Наш сайт сделан по технологии PWA — прогрессивное веб-приложение, а это значит, "
            "что вы можете установить его иконку прямо из браузера на экран «Домой».",
            "Наведите камеру смартфона на QR-код и перейдите по ссылке.",
            "Android — в браузере Chrome нажмите «Установить» и следуйте инструкциям.",
            "iOS — в браузере Safari нажмите ",
            " и в появившемся меню выберите пункт «На экран „Домой“»",
        ],
    )
    DESKTOP_VIEW_EN = NotificationInfo(
        id=6,
        title="Distribution in your mobile",
        message=[
            "Now you have all the functions of your personal account in your pocket!",
            "Our website is made using PWA technology — a progressive web application, "
            "which means that you can install its icon directly from the browser to the Home screen.",
        ],
    )
    START_MODERATION = NotificationInfo(
        id=26,
        title="Ваша площадка отправлена на модерацию.",
        message="Ваша площадка {place_link} отправлена на модерацию. {service}",
    )
    START_MODERATION_EN = NotificationInfo(
        id=26,
        title="Your place has been sent to moderation.",
        message="Your place {place_link} has been sent to moderation. {service}",
    )
    FINISH_MODERATION = NotificationInfo(
        id=27,
        title="Ваша площадка прошла модерацию!",
        message="Ваша площадка {place_link} прошла модерацию. {service}",
    )
    FINISH_MODERATION_EN = NotificationInfo(
        id=27,
        title="Your place passed moderation!",
        message="Your place {place_link} passed moderation. {service}",
    )
    REJECTED_MODERATION = NotificationInfo(
        id=28,
        title="Ваша площадка была отклонена.",
        message="К сожалению, ваша площадка {place_link} не прошла модерацию, подробнее в разделе {1}",
    )
    CONTRACT_CONCLUDED = NotificationInfo(
        id=16,
        title="Как начать монетизировать контент",
        message=[
            "Мы активировали для вас тестовый режим, и вы уже можете работать с инструментами монетизации от Маркета.",
            "Вознаграждение в это время будет накапливаться. А получить его можно, "
            "когда площадка пройдёт модерацию и вы заключите договор с Яндекс Маркетом. ",
        ],
    )

    @classmethod
    def get_base_notifications(cls):
        return [cls.DESKTOP_VIEW, cls.CONTRACT_CONCLUDED]

    @classmethod
    def get_moderation_notifications(cls):
        return [cls.START_MODERATION, cls.FINISH_MODERATION, cls.REJECTED_MODERATION]
