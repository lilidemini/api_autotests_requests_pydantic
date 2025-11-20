from furl import furl
from typing import Dict, Any, Optional
import json

from data.langs_domains import LANG_RU
from data.service_paths import PathTypes
from data.services_config_data import ServiceNames
from utilities.infra.crowd_helpers import replace_url_with_games_service
import tldextract


class URLBuilder:
    """Класс для построения базовых ссылок"""

    def __init__(
        self,
        config,
        base_url: str = None,
        tld: str = None,
        path: Optional[str] = None,
        query_params: Optional[Dict[str, Any]] = None,
        fragment: Optional[str] = None,
    ):
        self.config = config
        self._furl = furl(base_url) if base_url else furl(config.MAIN_URL)
        self.extracted_tld_url = tldextract.extract(self._furl.url)
        self.original_tld = self.extracted_tld_url.suffix

        if tld and tld != self.original_tld:
            self.set_tld(tld)

        if path:
            self.set_path(path)

        if query_params:
            self.add_query_params(query_params)

        if fragment:
            self.set_fragment(fragment)

    def set_tld(self, tld: str) -> 'URLBuilder':
        """Установка TLD (top-level domain), e.g. 'com' или 'de'"""
        extracted = self.extracted_tld_url
        new_domain = (
            f'{extracted.subdomain}.{extracted.domain}.{tld}' if extracted.subdomain else f'{extracted.domain}.{tld}'
        )

        self._furl.host = new_domain
        return self

    def set_path(self, path: str) -> 'URLBuilder':
        """Установка или замена path"""
        self._furl.path = path
        return self

    def add_path_segment(self, segment: str) -> 'URLBuilder':
        """Добавление path к ссылке (автоуправление слешами)"""
        self._furl.path.add(segment)
        return self

    def remove_all_query_params(self) -> 'URLBuilder':
        """Удаление всех query параметров"""
        self._furl.args.clear()
        return self

    def add_query_params(self, params: dict = None, **kwargs) -> 'URLBuilder':
        """Добавление или обновление query параметров (поддерживает параметры в виде dict и/или kwargs)"""
        if params:
            for key, value in params.items():
                self._process_param(key, value)

        for key, value in kwargs.items():
            self._process_param(key, value)

        return self

    def _process_param(self, key: str, value: Any) -> None:
        """Внутренний метод для расширения/обновления query параметров в взависимости от типа"""
        if isinstance(value, bool):
            # Если значение булевое - заменяем на новое значение
            self._furl.args[key] = str(value).lower()
        else:
            # Если текущее значение существует - пытаемся тоже дополнить существующим значением
            value = self._merge_existing_param(key, value)
            self._furl.args[key] = json.dumps(value, separators=(',', ':')) if isinstance(value, dict) else str(value)

    def _merge_existing_param(self, key: str, value: Any) -> Any:
        """Внутренний метод для расширения значений существующих параметров (вместо замены)"""
        current_value = self._furl.args.get(key)
        if current_value:
            try:
                current_dict = json.loads(current_value)
                value_dict = value if isinstance(value, dict) else json.loads(value)
                if isinstance(current_dict, dict) and isinstance(value_dict, dict):
                    # Объединяем словари, новые значения перезаписывают старые
                    current_dict.update(value_dict)
                    value = current_dict
            except (TypeError, json.JSONDecodeError):
                # Если не получилось распарсить, оставляем value значение
                pass
        return value

    def set_fragment(self, fragment: str) -> 'URLBuilder':
        """Установка URL fragment, e.g. #app=187515"""
        self._furl.fragment = fragment
        return self

    def build(self) -> str:
        """Возвращает URL в формате string"""
        return self._furl.url

    @classmethod
    def url(cls, config, url: str) -> 'URLBuilder':
        """Пересоздает класс URL builder из переданной URL"""
        return cls(config=config, base_url=url)


class ServiceURLBuilder(URLBuilder):
    """
    Класс для построения сервисо-специфичных ссылок. Поддерживает особенности сервисных ссылок и логики
    ! Рекомендуется к использованию !
    """

    def __init__(
        self,
        config,
        url: str = None,
        tld: str = None,
        path: Optional[str] = None,
        query_params: Optional[Dict[str, Any]] = None,
        fragment: Optional[str] = None,
    ):
        self.service_config = config.service_config
        if url:
            if self.service_config.enum_name_value not in url and 'admin' not in url:
                # заменяем ссылку при несовпадении сервиса и только для не-админ ссылок
                url = replace_url_with_games_service(url, self.service_config.url_base)
        super().__init__(config=config, base_url=url, tld=tld, path=path, query_params=query_params, fragment=fragment)

    def set_lang_directory(self, lang_code: str) -> 'ServiceURLBuilder':
        """Установка языковой директории в ссылке (e.g., '/en/...')"""
        segments = self._furl.path.segments
        expected_segment_count = 1 if self.service_config.domain_postfix else 0  # workaround for /games/ path

        if not lang_code:
            return self
        elif (
            segments
            and len(segments) > expected_segment_count
            and segments[expected_segment_count].isalpha()
            and len(segments[expected_segment_count]) == 2
        ):  # Replace existing lang
            segments[expected_segment_count] = lang_code
        else:  # Insert new lang
            segments.insert(expected_segment_count, lang_code)
        self._furl.path.segments = segments

        # Убираем последний слеш из пути, если он есть
        if self._furl.path.segments and self._furl.path.segments[-1] == '':
            self._furl.path.segments.pop()  # Удаляем пустой сегмент (который образуется из "/" в конце)

        return self

    def add_service_path_to_entity(self, path_type: PathTypes, path_value: str) -> 'ServiceURLBuilder':
        """Универсальный метод формирования пути по типу сущности (сервисо-специфичный на основе конфига)"""
        match path_type:
            case PathTypes.APP:
                path = self.service_config.paths.app
            case PathTypes.DIST_APP:
                path = self.service_config.paths.dist_app
            case PathTypes.CATEGORY:
                path = self.service_config.paths.category
            case PathTypes.TAG:
                path = self.service_config.paths.tag
            case _:
                raise ValueError(f'Unknown path type: {path_type}; please expand method')
        if path not in str(self._furl.path):
            self.add_path_segment(f'{path}/{path_value}')
        return self

    def set_game_path(self, game_id: str, is_dist_app: bool = False) -> 'ServiceURLBuilder':
        """Формирует путь к игре по ID игры (сервисо-специфичный на основе конфига)"""
        return self.add_service_path_to_entity(PathTypes.DIST_APP if is_dist_app else PathTypes.APP, game_id)

    def set_category_path(self, category_name: str) -> 'ServiceURLBuilder':
        return self.add_service_path_to_entity(PathTypes.CATEGORY, category_name)

    def set_tag_path(self, tag_name: str) -> 'ServiceURLBuilder':
        return self.add_service_path_to_entity(PathTypes.TAG, tag_name)

    def set_lang_query_params(self, lang: str) -> 'ServiceURLBuilder':
        """Логика старого URL генератора - если lang=ru, то не устанавливаем язык в ссылку,
        в остальных случаях - обязательно выставляем международный TLD и lang query param"""
        if lang and lang != LANG_RU:
            self.set_tld(self.config.service_config.main_international_tld).add_query_params(lang=lang)
        return self


def get_main_url_by_env(config, url_base: str, is_admin: bool = False) -> str:
    base_url = furl(f'https://{url_base}')

    subdomains = []
    if is_admin:
        subdomains.append('admin')
    env_subdomain = get_subdomain_by_env(config, is_admin=is_admin)
    subdomains.append(env_subdomain)

    host_parts = filter(None, [*subdomains, base_url.host])
    base_url.host = '.'.join(host_parts)

    return base_url.url


def get_subdomain_by_env(config, is_admin: bool = False) -> str:
    if is_admin:
        match config.ENV:
            case 'testing':
                subdomain = 'games-test'
            case _:
                subdomain = 'games-prestable'
    else:
        match config.ENV:
            case 'prestable':
                subdomain = 'games-prestable'
            case 'testing':
                subdomain = 'games-test'
            case 'crowdtest':
                subdomain = 'crowdtest.games' if config.GAMES_SERVICE == ServiceNames.YANDEX else 'crowdtest'
            case _:
                subdomain = ''
    return subdomain


def normalize_url(url: str) -> str:
    # метод для нормализации любой ссылки (через furl)
    return furl(url).url
