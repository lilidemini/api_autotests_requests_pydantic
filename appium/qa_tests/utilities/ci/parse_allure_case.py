import json
import argparse
import os
from urllib.parse import urlparse, parse_qs, urlunparse, urlencode


def create_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--resource',
        type=str,
    )
    parser.add_argument(
        '--report',
        type=str,
    )
    parser.add_argument(
        '--games_service',
        type=str,
    )
    return parser


def get_platform(parameters, test_name):
    """Получает платформу: из параметров или по названию теста."""
    if parameters:
        for param in parameters:
            if param.get('name') == 'platform':
                value = param.get('value', '').strip("'\"").lower()
                if 'mobile' in value:  # Проверяем на вхождение mobile (mobile, mobile_mini и т.д.)
                    return 'mobile'
                elif value:  # Любое другое непустое значение считаем desktop
                    return 'desktop'
    return 'mobile' if test_name and 'mobile' in test_name.lower() else 'desktop'


def new_description(description, games_service=None, parameters=None, test_name=None):
    """
    Добавляет фильтрацию по модулю и платформе в qlFilter URL.
    """
    parsed_url = urlparse(description)
    query_params = parse_qs(parsed_url.query)
    if 'qlFilter' not in query_params:
        return description

    # Определяем платформу из параметров или названия теста
    platform = get_platform(parameters, test_name)

    try:
        original_filter = json.loads(query_params['qlFilter'][0])
        new_filter = original_filter

        # Добавляем фильтр по модулю
        if games_service:
            new_filter = {"$and": [new_filter, {"cf": {"modules": {"$eq": games_service}}}]}

        # Добавляем фильтр по платформе
        new_filter = {"$and": [new_filter, {"cf": {"platform": {"$eq": platform}}}]}

        query_params['qlFilter'] = [json.dumps(new_filter, separators=(',', ':'))]
        new_query = urlencode(query_params, doseq=True)
        return urlunparse(
            (parsed_url.scheme, parsed_url.netloc, parsed_url.path, parsed_url.params, new_query, parsed_url.fragment)
        )
    except (json.JSONDecodeError, KeyError):
        return description


def parse_report_for_failed_cases(path_to_report, games_service=None):
    path_to_data = 'data/test-cases'
    full_path = os.path.join(path_to_report, path_to_data)
    all_case_files = os.listdir(full_path)
    all_failed_cases = []
    all_passed_cases = []
    print('Start parsing allure report for failed cases')
    for case in all_case_files:
        with open(f'{full_path}/{case}', 'r') as case_file:
            text = json.load(case_file)
            status = text.get('status')
            if status is None:
                continue
            description = new_description(
                description=text.get('description'),
                games_service=games_service,
                parameters=text.get('parameters', []),
                test_name=text.get('name'),
            )
            name = text.get('name')
            if status == 'passed' or status == 'skipped':
                all_passed_cases.append((name, description))
            else:
                all_failed_cases.append((name, description))

    failed_cases = [test_url for _, test_url in [x for x in all_failed_cases if x not in all_passed_cases]]
    return set(failed_cases)


if __name__ == '__main__':
    parser_args = create_parser()
    arguments = parser_args.parse_args()
    games_service = arguments.games_service
    urls = parse_report_for_failed_cases(
        os.path.join(arguments.resource, arguments.report), games_service=games_service
    )
    if urls:
        with open(f'{os.path.join(arguments.resource, "cases.txt")}', 'w') as file:
            print(*urls, file=file, sep='\n')
            print('Add cases: ', *urls, sep='\n')
    print('End of parsing')
