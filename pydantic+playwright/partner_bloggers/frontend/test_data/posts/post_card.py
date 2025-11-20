from enum import Enum

from partner_bloggers.backend.posts.constants import PostStatus

SHORT_POST_DETAILS = ["аккаунт: ", "дата создания: ", "рекламные ссылки: "]
FULL_POST_DETAILS = ["ссылка: ", "отправлен на модерацию: ", *SHORT_POST_DETAILS]

SHORT_ACTION_SHEET = ["Дублировать пост", "Создать еще один пост"]
FULL_ACTION_SHEET = ["Удалить пост", *SHORT_ACTION_SHEET]


class PostCard(Enum):
    CREATED = dict(
        icon="ColorWarningIcon",
        definitions=SHORT_POST_DETAILS,
        action_sheet_buttons=FULL_ACTION_SHEET,
    )
    APPROVED = dict(
        icon="ColorCheckIcon",
        definitions=FULL_POST_DETAILS,
        action_sheet_buttons=SHORT_ACTION_SHEET,
    )
    IN_PROGRESS = dict(
        icon="RecentIcon",
        definitions=FULL_POST_DETAILS,
        action_sheet_buttons=SHORT_ACTION_SHEET,
    )
    REJECTED = dict(
        icon="CancelIcon",
        definitions=FULL_POST_DETAILS,
        action_sheet_buttons=SHORT_ACTION_SHEET,
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.icon = self.result["icon"]
        self.definitions = self.result["definitions"]
        self.action_sheet_buttons = self.result["action_sheet_buttons"]


class PostCardTestData:
    def __init__(self, post_status: PostStatus) -> None:
        self.post_status = post_status
        self.test_data = PostCard[self.post_status.name]
