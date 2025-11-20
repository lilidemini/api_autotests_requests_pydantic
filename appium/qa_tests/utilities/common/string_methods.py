import re
import json

from unicodedata import normalize

from utilities.common.utils import error_with_attach


def check_symbols_not_in_text(actual_text: str, symbols_to_check: list):
    for symbol in symbols_to_check:
        assert symbol not in actual_text, (
            f'Symbol {symbol} was not expected to be found. ' f'Actual text to check: "{actual_text}"'
        )


def compare_lists(expected_list, actual_list, place=None, unify_enc=True, optional=None):
    if unify_enc:
        expected_list, actual_list = [normalize('NFKD', x) for x in expected_list], [
            normalize('NFKD', x) for x in actual_list
        ]
    if optional:
        expected_list, actual_list = [x for x in expected_list if x not in optional], [
            x for x in actual_list if x not in optional
        ]
    shortage = [x for x in expected_list if x not in actual_list]
    excess = [x for x in actual_list if x not in expected_list]
    placeholder = f' in {place}' if place else ''
    shortage_error = f'Elements were expected{placeholder}, but not found: {shortage}'
    excess_error = f'Elements were not expected{placeholder}, but found: {excess}'
    assert len(shortage) == 0, shortage_error
    assert len(excess) == 0, excess_error


def remove_last_slash(string: str) -> str:
    if string.endswith('/') or '/?' in string:
        return string[: string.rfind('/')] + string[string.rfind('/') + 1 :]
    else:
        return string


def assert_text_pairs(pairs):
    errors = []
    for left, right in pairs:
        if left != right:
            errors.append((left, right))
    assert not errors, error_with_attach('Пары значений текста не совпали', errors)


def clear_url_from_params(url):
    """
    Метод для очистки строки URL от всех параметров (оставляем только ссылку до символов ? и #)
    """
    return url.split('?')[0].split('#')[0]


def get_troubleshooting_expected_url(lang):
    return f'/support/games/{lang}/troubleshooting'


def replace_expected_url_path_by_service_config(driver, path):
    """
    Метод нужен для адаптации ожидаемого пути в ссылке (из параметризации, data строк и подобного)
    к кастомным путям на разных сервисах - указываются в service_config каждого сервиса.
    """
    default_paths_to_replace = {
        'app/': f'{driver.service_config.paths.app}/',
        'category': driver.service_config.paths.category,
        'tag/': f'{driver.service_config.paths.tag}/',
    }
    for default_path in default_paths_to_replace.keys():
        if default_path in path:
            path = path.replace(default_path, default_paths_to_replace[default_path])
            break
    return path


def normalize_string(text: str) -> str:
    """
    Заменяет все символы перевода строки (\n) на пробелы и сокращает множественные пробелы до одного.
    Возвращает обработанную строку без переводов строк и с одиночными пробелами.
    """
    return re.sub(r'[\n\s]+', ' ', text).strip()


def merge_flags(params: dict, flags_params: dict) -> dict:
    """
    Метод нужен когда у нас есть два словаря с различными флагами, а сами флаги "flags={}" являются строкой в словаре.
    """
    flags = json.loads(params.get('flags', '{}'))
    flags.update(flags_params)
    params['flags'] = json.dumps(flags)
    return params


def normalize_strings_in_json(obj):
    """Рекурсивно заменяет неразрывные пробелы в строках JSON на обычные пробелы"""
    if isinstance(obj, str):
        return obj.replace('\xa0', ' ')
    elif isinstance(obj, dict):
        return {key: normalize_strings_in_json(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [normalize_strings_in_json(item) for item in obj]
    return obj
