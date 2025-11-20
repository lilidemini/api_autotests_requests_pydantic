from pydantic import StrictInt
from pydantic.main import BaseModel


class EmailDbModel(BaseModel):
    execution_rate: StrictInt
    completed: bool = None
    step: StrictInt
    scenario_type_id: StrictInt
    params: dict = {}
    is_cpa: bool = False
