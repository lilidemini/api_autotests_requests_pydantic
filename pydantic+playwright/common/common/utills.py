import random
import re
import string

from decimal import Decimal


def to_snake_case(str_to_format: str) -> str:
    """Преобразование строки к snake case"""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", str_to_format).lower()


def to_pythonic_dict(items_to_format):
    """Преобразование ключей словаря к snake case"""
    if not items_to_format:
        return None
    if isinstance(items_to_format, list):
        return [
            to_pythonic_dict(item) if isinstance(item, dict | list) else item
            for item in items_to_format
        ]
    return {
        to_snake_case(key): to_pythonic_dict(value)
        if isinstance(value, dict | list)
        else value
        for key, value in items_to_format.items()
    }


def generate_random_string(length: int = 5):
    return "".join(random.choices(string.ascii_lowercase, k=length))


def generate_random_digits(length: int = 5):
    return "".join(random.choices(string.digits, k=length))


def generate_random_string_with_symbols(length: int = 5):
    return "".join(random.choices(string.printable, k=length))


def round_decimal(value: str | int | float | Decimal):
    value = float(Decimal(value).quantize(Decimal(".01")))
    return int(value) if int(value) == value else value


def flat_list(_list: list):
    return [sub_item for item in _list for sub_item in item]


def format_number_to_str(value: str | int | float | Decimal):
    return f"{value:,}".replace(",", " ")


def format_place_name(name: str):
    return re.sub(r"(https://|www.)", "", name)


def count_sum(list_to_sum: list):
    return round(round_decimal(sum([item for item in list_to_sum if item])), 2)


def sort_values(values: list, attributes: list):
    for attribute in attributes:
        [value.__getattribute__(attribute).sort() for value in values]


def get_random_substring(text: str, length: int = 5):
    length = min(len(text), length)
    start_index = random.randint(0, len(text) - length)
    return text[start_index : start_index + length]
