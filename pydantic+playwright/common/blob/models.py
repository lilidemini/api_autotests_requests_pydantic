from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class FileUpload(BaseModel):
    key: StrictInt | None
    filename: StrictStr
    content_type: StrictStr
    blob: StrictStr | None


class FileUploadResponse(BaseModel):
    data: FileUpload
    result: StrictStr
