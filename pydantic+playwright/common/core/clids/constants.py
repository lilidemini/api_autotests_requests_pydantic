from enum import Enum


class ErrorMessages(Enum):
    FILTERS_REQUIRED = "Request must have at least one of the following filters"
