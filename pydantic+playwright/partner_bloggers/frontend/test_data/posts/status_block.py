from enum import Enum

from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.backend.posts.test_data import PostRejectReasons


class StatusBlock(Enum):
    CREATED = dict(
        title="Приложите ссылку на пост",
        button="Приложить",
        description=None,
        input="Ссылка на пост",
    )
    APPROVED = dict(
        title="Пост прошел модерацию", button=None, description=None, input=None
    )
    IN_PROGRESS = dict(
        title="Пост на модерации",
        button=None,
        description="Вознаграждение будет начислено только за посты, прошедшие модерацию",
        input=None,
    )
    REJECTED = dict(
        title="Пост отклонен!",
        button=None,
        description=PostRejectReasons.get_reject_reasons_captions(),
        input="Ссылка на пост",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.button = self.result["button"]
        self.description = self.result["description"]
        self.input = self.result["input"]


class StatusBlockTestData:
    def __init__(self, post_status: PostStatus) -> None:
        self.post_status = post_status
        self.test_data = StatusBlock[self.post_status.name]
