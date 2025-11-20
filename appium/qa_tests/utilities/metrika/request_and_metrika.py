import json
import re
import time

from retry import retry
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from urllib.parse import unquote
from urllib.parse import urlparse, parse_qs

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from utilities.common.utils import error_with_attach, remove_symbol_from_hash_value


def get_metrika_logs(driver, logs=None):
    """
    Сборов логов с запросами. Возвращает список логов.
    """
    if logs is None:
        logs = []
    logs_raw = [json.loads(lr["message"])["message"] for lr in driver.get_log("performance")]
    logs_ready = [x for x in logs_raw if x['method'] == 'Network.requestWillBeSent']
    for element in logs_ready:
        log = {
            'page': element['params']['documentURL'],
            'url': unquote(element['params']['request']['url']),
            'requestId': element['params']['requestId'],
            'timestamp': element['params']['timestamp'],
        }
        if element['params']['request']['method'] == 'POST' and 'postData' in element['params']['request'].keys():
            log.update({'postData': unquote(element['params']['request']['postData'])})

        if log['requestId'] not in [x['requestId'] for x in logs]:
            logs.append(log)
    return logs


@allure.step('Ожидание получения отправленного запроса')
@retry(TimeoutException, tries=150, delay=0.2, max_delay=0.5, jitter=0.1, logger=None)
def wait_metrika_request_sent(driver, in_url=None, logs=None, in_post_data=None):
    """
    Ожидание или проверка отправленного запроса, фильтруемого по полям in_url ИЛИ in_post_data.

    Аргументы:
    in_url -- строка для фильтрации по полю url лога
    in_post_data -- строка для фильтрации по полю postData лога
    logs -- список уже собранных логов
    Возвращает: ничего, метод падает, если фильтр по логам не нашел ничего после указанного количества попыток retries.
    """

    if logs is None:
        logs = []
    logs = get_metrika_logs(driver, logs)
    for log in logs:
        if in_url:
            if in_url in log['url']:
                return
        if in_post_data and log.get('postData'):
            if in_post_data in log['postData']:
                return
    checked_params = (
        f'{" url susbstring: " + in_url if in_url else ""}'
        f'{" post_data_substring: " + in_post_data if in_post_data else ""} '
    )
    raise TimeoutException(f'Запрос в метрику с {checked_params} не появился в логах за 50 секунд.')


@retry(TimeoutException, tries=150, delay=0.3, max_delay=0.6, jitter=0.1, logger=None)
def get_specific_request(driver, in_url=None, logs=None, in_post_data=None):
    """
    Получение запроса из логов, фильтруемого по полям in_url или in_post_data.

    Аргументы:
    in_url -- строка для фильтрации по полю url лога
    in_post_data -- строка для фильтрации по полю postData лога
    logs -- список уже собранных логов
    retries - количество ретраев с паузой
    time_between_retries - время для паузы между попытками (в секундах)
    Возвращает: dict - лог одного найденного запроса или упадет с ошибкой.
    """

    if logs is None:
        logs = []
    logs = get_metrika_logs(driver, logs)
    for log in logs:
        if in_url:
            if in_url in log['url']:
                return log
        if in_post_data:
            if in_post_data in log.get('postData', str()):
                return log
    checked_params = (
        f'{" ожидаемым url: " + in_url if in_url else ""}'
        f'{" ожидаемым текстом в post_data: " + in_post_data if in_post_data else ""} '
    )
    raise TimeoutException(f'Запрос в метрику с {checked_params} не появился в логах после 100 попыток.')


@allure.step('Получение запроса из логов по переданному паттерну {post_data_pattern}')
def get_log_by_regex(driver, post_data_pattern, logs=None, retries=100, time_between_retries=0.2, in_url=None):
    """
    Получение запроса из логов, postData которого находит что-либо по переданному паттерну.

    Аргументы:
    post_data_pattern -- паттерн (регулярное выражение) для поиска в postData
    logs -- список уже собранных логов
    retries - количество ретраев с паузой
    time_between_retries - время для паузы между попытками (в секундах)
    in_url -- дополнительно можно указать для поиска post_data_pattern внутри URL
    Возвращает: dict - лог одного найденного запроса или False (если не нашли лог).
    """

    if logs is None:
        logs = []
    time.sleep(time_between_retries)  # initial wait before first look into logs
    logs = get_metrika_logs(driver, logs)
    while retries > 0:
        logs = get_metrika_logs(driver, logs)
        for log in logs:
            log_post_data = log.get('postData', str())
            if re.search(post_data_pattern, log_post_data):
                return log

            if in_url:
                log_url = log.get('url', str())
                if re.search(post_data_pattern, log_url):
                    return log

        retries -= 1
        if retries == 0:
            return False
        time.sleep(time_between_retries)


@allure.step('Получение списка запроса из логов, фильтруемого по полям {in_post_data}')
def get_requests_by_post_data(driver, in_post_data, logs=None):
    """
    Получение списка запроса из логов, фильтруемого по полям in_post_data

    Аргументы:
    in_post_data -- строка для фильтрации по полю postData лога
    logs -- список уже собранных логов
    Возвращает: list - список с найденными postData запросами
    """
    if logs is None:
        logs = []

    logs = get_metrika_logs(driver, logs)
    wait_metrika_request_sent(driver, logs=logs, in_post_data=in_post_data)
    results = list()

    for log in logs:
        log_post_data = log.get('postData', str())
        if in_post_data in log_post_data:
            results.append(log_post_data)
    return results


@retry(TimeoutException, tries=100, delay=0.3, max_delay=0.6, jitter=0.1, logger=None)
def get_metrika_requests_sent(driver, expected_count, in_post_data=None, logs=None):
    """
    Метод нужен для получения ожидаемого количества логов с нужной postData
    expeted_count - ожидаемое количество логов, которое хотим получить
    in_post_data - паттерн по которому будем искать логи
    метод выполняется до тех пор, пока не получим нужное количество логов, или закончатся ретраи
    """
    result = get_requests_by_post_data(driver, in_post_data, logs=logs)
    if str(result).count(in_post_data) >= expected_count:
        return result
    else:
        raise TimeoutException(f'Запрос в метрику с {in_post_data} не появился в логах после 100 попыток.')


def get_metrika_values_from_post_data_log(post_data_log, expected_field_name, assert_on=True):
    """
    Получение значений определенного поля из postData-части запроса метрики
    (например, из лога вида '/type=shortcut_popup_check/can_show=false/rn=469355934/is_gdpr=0/...').

    post_data_log можно получить из найденного лога, например:
        log = get_specific_request(driver, in_post_data='type=adv_show/tag=interstitial')
        post_data_log = log.get('postData', str())

    Аргументы:
    post_data_log -- строка с логом метрики
    expected_field_name -- строка, поле-ключ, значение которого нужно получить
    Возвращает: list(str) - список строковых значений по переданному ключу
    """
    found_values = []
    for log_part in post_data_log.split('/'):
        if not log_part:
            continue

        kv_parts = log_part.split('=', maxsplit=1)
        if len(kv_parts) < 2:
            continue

        field_name, field_value = kv_parts

        if field_name == expected_field_name:
            found_values.append(field_value)

    if assert_on:
        assert len(found_values), error_with_attach(
            f'Не нашли ни одного значения {expected_field_name} в логах', post_data_log
        )
    return found_values


def get_events_on_field_value_match_from_list(event_list, expected_field_name, expected_value):
    """
    Данный метод позволяет найти все логи по заданным параметрам из списка логов.
    Возвращаем список с логами, которые попали под критерии поиска
    """
    result_list = []
    for event in event_list:
        actual_value = get_metrika_values_from_post_data_log(event, expected_field_name, assert_on=False)
        if actual_value:
            if expected_value in actual_value:
                result_list.append(event)
    assert len(result_list), f'Не нашли ни одного значения в логах с параметром {expected_field_name}={expected_value}'
    return result_list


@allure.step('Получение событий из запроса, фильтруемых по {in_post_data}')
def get_only_specific_events_from_metrika_logs(driver, post_data_logs: list, in_post_data: str, expected_split=None):
    """
    Один запрос в метрику может содержать множество событий.
    Метод позволяет отфильтровать в список только те события, которые содержат строку in_post_data

    NB: Если в автотесте нужно использовать только первый метричный ивент (только один) -
    рекомендуется использовать get_one_specific_post_data_event

    Аргументы:
    driver -- инстанс вебдрайвера
    post_data_logs -- список postData логов (можно получить с помощью get_requests_by_post_data)
    in_post_data -- строка для фильтра
    expected_split -- строка, которая делит ивенты в метричных запросах. По дефолту это '/*{expected_url}'
    Возвращаем список с логами, которые попали под критерии поиска
    """
    if not expected_split:
        # TODO: Убираем query параметры (все после ?) и сам знак ? из URL.
        # Оставить expected_split = f'/*{driver.current_url}' после фикса бага https://st.yandex-team.ru/GAMES-39314
        base_url = driver.current_url.split('?')[0]
        expected_split = f'/*{base_url}'

    filtered_events = list()
    for log in post_data_logs:
        splitted_logs = log.split(expected_split)
        for separate_log in splitted_logs:
            if in_post_data in separate_log:
                filtered_events.append(separate_log)
    return filtered_events


def check_query_params_in_url_and_metrika(driver, expected_params: dict, logs=None, decode_url=False):
    """
    Метод для проверки, что ожидаемый дикт с параметрами есть в URL и отправляется в логи
    """
    if logs is None:
        logs = []

    url_to_check = unquote(driver.current_url) if decode_url else driver.current_url

    with allure.step(f'Проверка, что UTM-метки {expected_params} отправляются в метрику и есть в URL'):
        for key, value in expected_params.items():
            assert f'{key}={value}' in url_to_check, f'В фактическом URL "{url_to_check}" нет "{key}={value}"'
            wait_metrika_request_sent(driver, logs=logs, in_post_data=f'{key}={value}')


@retry(TimeoutException, tries=50, delay=0.2, max_delay=0.5, jitter=0.1, logger=None)
def get_specific_console_log(driver, expected_log: str, logs=None):
    if logs is None:
        logs = []

    logs = get_console_logs(driver, logs=logs)
    for log in logs:
        if expected_log in log:
            return log
    raise TimeoutException(f'В логах консоли нет сообщения "{expected_log}" после 50 попыток.')


@allure.step('Получение логов консоли')
def get_console_logs(driver, logs=None):
    if logs is None:
        logs = []
    console_logs = [log.get('message', '{}').encode().decode('unicode-escape') for log in driver.get_log('browser')]
    logs.extend(console_logs)
    return logs


@allure.step('Получение значения ad_seq_id с паттерном {in_post_data}')
def get_ad_seq_id_adv(driver, in_post_data: str, expected_post_data_pattern=None):
    ad_seq_id_pattern = r'ad_seq_id=([a-zA-Z0-9\-]+)(?=/)'
    if not expected_post_data_pattern:
        expected_post_data_pattern = in_post_data
    log = get_log_by_regex(driver, expected_post_data_pattern)
    assert log, f'Лог {expected_post_data_pattern} не был найден в запросах.'
    post_data_log = log.get('postData', str())

    filtered_logs = get_only_specific_events_from_metrika_logs(
        driver, post_data_logs=[post_data_log], in_post_data=in_post_data, expected_split='\n'
    )

    ad_seq_id_value = re.search(ad_seq_id_pattern, filtered_logs[0]).group(1)
    return ad_seq_id_value


def merge_logs_into_one(logs):
    return ''.join(log for log in logs)


def get_request_sent(driver, expected_request_url, expected_code=None):
    logs = [json.loads(line.get('message', '{}')).get('message', {}) for line in driver.get_log('performance')]
    pattern = re.compile(expected_request_url)

    for line in logs:
        if line.get('method') == 'Network.responseReceived':
            params = line.get('params', {})
            response = params.get('response', {})
            url = response.get('url', None)

            if pattern.search(url):
                if expected_code:
                    status = response['status']
                    if status != expected_code:
                        continue
                return response
    return dict()


@allure.step('Получение запроса, содержащего {expected_request_url}, среди запросов с полученным ответом.')
def get_request_sent_with_retries(driver, expected_request_url, sleep_time=2, retries=3, expected_code=None):
    response = {}
    for attempt in range(retries):
        response = get_request_sent(driver, expected_request_url=expected_request_url, expected_code=expected_code)
        if response:
            break
        time.sleep(sleep_time)
    return response


@allure.step('Проверка отправки метрики клика')
def metrika_multiple_objects_click(driver, objects: list, request_str: str, in_post_data=False):
    not_sent = 0
    exc = None
    for obj in objects:
        obj.click()
        try:
            if in_post_data:
                wait_metrika_request_sent(driver, in_post_data=request_str)
            else:
                wait_metrika_request_sent(driver, request_str)
            break
        except TimeoutException as te:
            exc = te
            not_sent += 1
            continue
    if len(objects) == not_sent:
        raise exc


def convert_logs_data(log) -> dict:
    """Метод, который разбирает лог и превращает его в словарь. Может быть удобен, если нужно искать или обращаться
    к конкретным полям в логе или проверять их наличие/отсутствие"""

    converted_log = {}
    log_items = log.split('/')
    for item in log_items:
        if '=' in item:
            k, v = item.split('=', 1)
            converted_log[k] = v
    return converted_log


def extract_redir_data_from_url(url) -> dict:
    """Метод, который парсит данные, перечисленные в параметре redir-data в урле. Будет нужен для проверки
    корректности этих данных и на случай, если эти данные будут меняться.

    Разъяснение:
    parsed_url -- парсится сам урл (разбивается на логические части)
    parsed_query -- словарь, содержащий результат парсинга в query-параметрах после # (функция parse_qs
    как раз для этого - parse query string)
    redir_data -- сюда кладется строка, полученная из значения redir-data
    Далее это строка декодируется (чтобы убрать из неё всякие процентики) и из неё формируется словарь
    return {} -- если после парсинга урла в redir_data получен None, то по дефолту метод вернет пустой словарь
    """

    parsed_url = urlparse(url)
    parsed_query = parse_qs(parsed_url.fragment)
    redir_data = parsed_query.get('redir-data', [None])[0]
    if redir_data:
        return json.loads(unquote(redir_data))
    return {}


@allure.step('Получаем значение параметра {param} из hash-значения')
def extract_param_from_hash(driver, param) -> dict:
    """Метод, который парсит данные, указанные в параметре param из hash-значения.

    Разъяснение:
    param -- параметр, который нужно получить из hash-значения
    hash_value -- строка с hash значением
    parsed_query -- словарь, содержащий результат парсинга в query-параметрах
    redir_data -- словарь, содержащий результат парсинга значения redir-data
    search_query -- содержащая результат парсинга значения search_query
    return {} -- если после парсинга hash в redir_data получен None, то по дефолту метод вернет пустой словарь
    """
    hash_value = driver.execute_script('return locationService.hash')
    hash_value = remove_symbol_from_hash_value(hash_value)
    parsed_query = parse_qs(hash_value)
    match param:
        case 'search_query':
            search_query = parsed_query.get('search_query')
            assert search_query, 'Не получили поле search_query в hash-значении'
            return search_query
        case 'redir-data':
            redir_data = parsed_query.get('redir-data', [None])[0]
            if redir_data:
                try:
                    return json.loads(unquote(redir_data))
                except (json.JSONDecodeError, TypeError):
                    return {}
            return {}


@allure.step('Проверяем рекламные логи типа {tag_type} на наличие ожидаемых данных')
def check_adv_logs_for_additional_data(driver, event_param_list: list[tuple], tag_type: str) -> list:
    """
    Метод для проверки списка рекламных логов, находит и проверяет их по параметрам tag=, type=
    и дополнительно указанному значению, например, провайдеру.
    На вход принимает:
    driver,
    event_param_list -- список с tuple (event_type, additional_data_check), первым указываем ожидаемый type= event,
                        вторым любое дополнительное поле, проверяемое в логе, например, ('adv_try_open', 'prebid_tgo')
    tag_type -- значение tag= (interstitial, rewarded, etc.)
    """
    logs_to_return = []
    soft_assert = SoftAsserts()
    logs = get_metrika_logs(driver)
    for sent_event, additional_check in event_param_list:
        required_parts_of_log = [f'type={sent_event}', f'tag={tag_type}', additional_check]
        with allure.step(f'Ждем, когда отправится метрика type={sent_event}'):
            found_log = get_log_by_regex(driver, post_data_pattern=f'type={sent_event}/.*tag={tag_type}', logs=logs)
            soft_assert.assert_true(found_log, f'Не получили лог по паттерну type={sent_event}/.*tag={tag_type}')
            if found_log:
                results = get_filtered_requests_by_regex(
                    driver, post_data_pattern=f'type={sent_event}.*?tag={tag_type}', logs=logs
                )
                filtered_logs = get_only_specific_events_from_metrika_logs(
                    driver, post_data_logs=results, in_post_data=f'tag={tag_type}'
                )
                filtered_logs = get_only_specific_events_from_metrika_logs(
                    driver, post_data_logs=filtered_logs, in_post_data=f'type={sent_event}'
                )
                filtered_logs = get_only_specific_events_from_metrika_logs(
                    driver, post_data_logs=filtered_logs, in_post_data=additional_check
                )
                soft_assert.assert_true(
                    any(additional_check in log for log in filtered_logs),
                    f'Ни один лог {sent_event} не содержит {required_parts_of_log}',
                )
                logs_to_return.append(filtered_logs)
    soft_assert.assert_all()
    return logs_to_return


@allure.step('Поиск логов с паттерном {pattern} и значениями {events_to_check} среди отправленных запросов')
def check_multiple_logs_by_regex(driver, pattern: str, events_to_check: list[str], logs: list = None) -> None:
    """
    Метод для soft assert проверки списка рекламных логов, он подставляет лог в указанный паттерн и ищет такой запрос.
    На вход принимает:
    driver,
    pattern -- строковое значение с пустыми кавычками {} там, где будет кастомизация паттерна,
               например, 'type={}/tag=interstitial'
    events_to_check -- список строк, которые надо будет по очереди подставить в паттерн для проверки
    logs -- список собранных ранее логов (если нужно выполнить несколько проверок на одном наборе логов)
    """
    if logs is None:
        logs = []
    logs = get_metrika_logs(driver, logs=logs)
    soft_assert = SoftAsserts()
    for event in events_to_check:
        post_data_pattern = pattern.format(event)
        log = get_log_by_regex(driver, post_data_pattern, logs=logs, in_url=True)
        soft_assert.assert_true(log, f'Запрос в метрику с паттерном `{post_data_pattern}` не появился в логах')
    soft_assert.assert_all()


@allure.step('Ищем и собираем все подходящие по паттерну {post_data_pattern} логи')
def get_filtered_requests_by_regex(driver, post_data_pattern, logs=None):
    """
    Метод собирает в список все логи postData, найденные по заданному паттерну и возвращает его.
    На вход принимает:
    driver,
    post_data_pattern -- строковое значение с регулярным выражением
    """
    if logs is None:
        logs = []
    logs = get_metrika_logs(driver, logs)
    requests = []
    for log in logs:
        log_post_data = log.get('postData', str())
        if re.search(post_data_pattern, log_post_data):
            requests.append(log_post_data)
    return requests


@allure.step('Подсчитываем количество событий, соответствующих regex паттерну {pattern}')
def count_events_by_regex(driver, pattern, min_expected_count, logs=None, retries=100, delay=0.5):
    """
    Метод подсчитывает количество событий, соответствующих regex паттерну.
    Разделяет события по \r\n и считает каждое отдельно.
    При указании expected_count делает ретраи с нарастающим подсчетом событий.
    На вход принимает:
    pattern -- строковое значение с регулярным выражением
    logs -- список уже собранных логов (опционально)
    expected_count -- ожидаемое количество событий
    retries -- максимальное количество попыток
    delay -- задержка между попытками в секундах
    Возвращает количество найденных событий
    """
    if logs is None:
        logs = []
    compiled_pattern = re.compile(pattern)
    for _ in range(retries):
        logs = get_metrika_logs(driver, logs)
        count = 0
        for log in logs:
            if log_postdata := log.get('postData'):
                events = log_postdata.split('\r\n')
                for event in events:
                    if compiled_pattern.search(event):
                        count += 1
        if count >= min_expected_count:
            return count
        time.sleep(delay)
    raise TimeoutException(f'Найдено {count} событий, ожидалось минимум {min_expected_count} событий')


@retry(TimeoutException, tries=10, delay=1, max_delay=2, jitter=0.1, logger=None)
@allure.step('Получение тела ответа от всех запросов, содержащих {expected_request_url}.')
def get_response_body_list_by_url(driver, expected_request_url):
    """
    Метод фильтрует все запросы с полученным ответом по URL expected_request_url.
    Возвращает список, который содержит в себе dict() с телом ответа для всех найденных запросов.
    """
    logs = [json.loads(line.get('message', '{}')).get('message', {}) for line in driver.get_log('performance')]
    result_list = list()

    for line in logs:
        if line.get('method') == 'Network.responseReceived':
            params = line.get('params', {})
            response = params.get('response', {})

            if expected_request_url in response.get('url'):
                response_body = driver.get_response_body_by_request_id(params.get('requestId', None))
                if isinstance(response_body, str):
                    # не обрабатываем ответы, которые не смог получить драйвер
                    continue
                parsed_body = json.loads(response_body.get('body', str()))
                result_list.append(parsed_body)
    if not result_list:
        raise TimeoutException(f'Не нашли ответов на запрос "{expected_request_url}" после 10 попыток')
    return result_list


def get_one_specific_post_data_event(driver, in_post_data: str, in_url: str = None, logs=None):
    """
    Метод подходит для того, чтобы получать единственный ивент из Post Data содержимого логов:
    - сначала фильтруем запрос по in_post_data (ищем dict запроса)
    - потом в этом запросе ищем только один нужный ивент (один лог может содержать сразу несколько ивент метрик)
    - возвращаем первый такой найденный ивент
    Тест проверяет наличие находок и падает, если что-то не найдет
    """
    if logs is None:
        logs = []
    logs = get_metrika_logs(driver, logs)

    log_for_search = get_specific_request(driver, in_post_data=in_post_data, in_url=in_url, logs=logs)
    post_data_log = log_for_search.get('postData', str())
    assert post_data_log, error_with_attach(f'Не нашли postData части в логе {in_post_data}', log_for_search)
    only_specific_events = get_only_specific_events_from_metrika_logs(
        driver, post_data_logs=[post_data_log], in_post_data=in_post_data
    )
    assert only_specific_events, 'Не смогли отфильтровать события, проверить код разделения на события'
    return only_specific_events[0]


@allure.step('Поиск лога по паттерну "{expected_pattern}" с проверкой ожидаемых полей')
def check_event_fields(driver, expected_pattern, fields_to_check):
    found_log = get_log_by_regex(driver, expected_pattern, in_url=expected_pattern)
    assert found_log, f'Лог {expected_pattern} не был найден в запросах.'
    log_data = found_log.get('postData', found_log.get('url', ''))
    checks_expected_fields_in_log_not_empty(fields_to_check, log_data)


@allure.step('Проверка, что в найденном логе есть поля {fields_to_check} и они не пустые')
def checks_expected_fields_in_log_not_empty(fields_to_check, log_data):
    for field in fields_to_check:
        match = re.search(rf'/{field}=[^/]+', log_data)
        assert match, error_with_attach(f'Поле "{field}" отсутствует в логе или оно пустое', log_data)


@retry(TimeoutException, tries=5, delay=2, logger=None)
def get_expected_event_counts(driver, log_type: str, expected_count: int, pattern: str, logs: list):
    """
    Метод собирает и считает ивенты, а потом сравнивает количество этих ивентов с ожидаемым - и если что идет дособирать снова по ретраю.
    На вход принимает:
    driver,
    log_type -- строковое значение с необходимыми ивентами
    expected_count -- числовое значение с необходимым количеством ивентов
    pattern -- строковое значение с необходимым паттерном
    logs -- список собранных логов
    """
    log_from_metrika = f'type={log_type}'
    expected_log = pattern.format(log_from_metrika)
    with allure.step(f'Собираем логи {log_from_metrika} и объединяем в один'):
        request_logs = get_requests_by_post_data(driver, in_post_data=log_from_metrika, logs=logs)
        filtered_logs = get_only_specific_events_from_metrika_logs(
            driver, post_data_logs=request_logs, in_post_data=log_from_metrika
        )
        merged_log = merge_logs_into_one(filtered_logs)
    with allure.step(f'Подсчитываем количество логов "{expected_log}"'):
        count = merged_log.count(expected_log)
        if count != expected_count:
            raise TimeoutException(
                error_with_attach(
                    f'Количество логов "{expected_log}": {count}. Ожидали увидеть {expected_count}.', filtered_logs
                )
            )


@allure.step('Ожидание загрузки скрипта метрики')
def wait_for_metrika_script_loaded(driver, expected_pattern: str, timeout: int = 50):
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script(
                """
                const counterId = window.appData?.metrika?.counterId;
                return Boolean(window[`yaCounter${counterId}`]) === true;
                """
            )
        )
    except TimeoutException:
        raise TimeoutException(f'Скрипт метрики {expected_pattern} не был загружен за {timeout} секунд')
