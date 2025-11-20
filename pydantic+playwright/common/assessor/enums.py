from enum import (
    Enum,
    StrEnum,
)


class StTransition(Enum):
    CLOSED = "closed"
    ACCEPTED = "accepted"
    CONFIRMED = "confirmed"
    NEED_INFO = "need_info"
    REJECTED = "rejected"
    AGREEMENT_CONCLUDED = "agreement_is_concluded"
    EXCLUDED = "excluded"
    UNLINKED = "unlinked"


class StCaption(Enum):
    CLOSED = "Закрыто"
    ACCEPTED = "Принято"


class ModerationStatus(StrEnum):
    READY = "Ready"
    WAIT_VERDICT = "Wait Verdict Process"
    WAIT_REQUEST = "Wait Request"
    WAIT_CHECK = "Wait check for auto-approve"

    @classmethod
    def get_moderation_statuses(cls):
        return list(cls)
