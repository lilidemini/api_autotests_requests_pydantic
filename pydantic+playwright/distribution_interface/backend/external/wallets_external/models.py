from pydantic import (
    StrictInt,
    StrictStr,
)
from pydantic.main import BaseModel


class Period(BaseModel):
    start_day: StrictInt
    end_day: StrictInt
    month: StrictInt


class Wallet(BaseModel):
    type: StrictStr
    value: float
    will_pay_value: float | None
    currency: StrictStr
    period: Period
    service_id: StrictInt | None
    user_id: StrictInt
    is_trial: bool | None


class WalletResponse(BaseModel):
    data: list[Wallet]
