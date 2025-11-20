from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class ProgramModel(BaseModel):
    id: StrictInt
    name: StrictStr
    title_ru: StrictStr
