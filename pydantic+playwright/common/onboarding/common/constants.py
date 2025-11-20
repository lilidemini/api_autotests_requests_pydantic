from enum import Enum

from config import conf


class TimelineStatus(Enum):
    PLACE_ADDED = 0
    PLACE_CONFIRMED = 1
    PROGRAMS_CONNECTED = 2
    PLACE_CHECKED = 3
    SIGNUP_FORM_FILLED = 4
    TOOL_PLACED = 5
    CONTRACT_CONCLUDED = 6
    AUDI_ACTIONS = 7
    TARGET_ACTIONS = 8
    FIRST_PAYMENT = 100
    COMPLETE_REJECTED = 200
    REJECTED = 300

    @classmethod
    def pb_statuses_with_contract(cls):
        return [cls.CONTRACT_CONCLUDED, cls.TARGET_ACTIONS, cls.FIRST_PAYMENT]

    @classmethod
    def statuses_wo_timeline(cls):
        return (
            [cls.COMPLETE_REJECTED, cls.REJECTED]
            if conf.is_pb
            else [cls.COMPLETE_REJECTED, cls.REJECTED, cls.FIRST_PAYMENT]
        )

    @classmethod
    def statuses_wo_service_info(cls):
        return [cls.PLACE_ADDED, cls.PLACE_CONFIRMED]
