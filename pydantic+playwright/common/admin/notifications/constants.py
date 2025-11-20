from enum import Enum

from common.admin.notifications.models import NotificationInfo


class NotificationType(Enum):
    PROMO = NotificationInfo(id=24, place="corner", place_id=1)
    RING = NotificationInfo(id=36, place="ring", place_id=2)
    TOP = NotificationInfo(id=37, place="header", place_id=3)

    @classmethod
    def get_type_by_id(cls, _id: int):
        return next(_type for _type in cls if _type.value.id == _id)
