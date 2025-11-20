import base64

from enum import Enum
from pathlib import Path
from typing import Any

import allure

from common.blob.models import (
    FileUpload,
    FileUploadResponse,
)
from common.common.api_client import ApiClient
from config import conf
from faker import Faker


class BlobEndpoints(Enum):
    UPLOAD = "/blob/file/"


class Blob:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "ru"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @staticmethod
    def get_content(path_to_file: Path) -> str:
        with Path(path_to_file).open("rb") as img:
            return base64.b64encode(img.read()).decode("utf-8")

    @allure.step("Загрузить файл в хранилище")
    def upload_file(self, path_to_file: Path) -> FileUpload:
        return FileUploadResponse(
            **self.api.post(
                path=BlobEndpoints.UPLOAD.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
                json=FileUpload(
                    blob=self.get_content(path_to_file),
                    filename=Faker().file_name(extension="png"),
                    content_type="image/png",
                ).dict(),
            ).json()
        ).data
