from typing import Any

import psycopg2

from config import conf


class DbClient:
    def __init__(self, cursor_factory=None):
        self.connection_string = conf.connection_string
        self.connector = None
        self._cursor = None
        self.cursor_factory = cursor_factory

    def __enter__(self):
        self.connector = psycopg2.connect(self.connection_string)
        self._cursor = self.connector.cursor(cursor_factory=self.cursor_factory)
        return self

    @property
    def cursor(self) -> psycopg2.extensions.cursor:
        return self._cursor

    def get_list(self, query: str) -> list[Any]:
        self.cursor.execute(query)
        return [value[0] for value in self.cursor.fetchall()]

    def get_dict(self, query: str) -> dict[Any, Any]:
        self.cursor.execute(query)
        return {value[0]: value[1] for value in self.cursor.fetchall()}

    def select_all(self, query: str) -> list[Any]:
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_first_value(self, query: str) -> Any:
        self.cursor.execute(query)
        result = self.cursor.fetchone()
        if not result:
            return None
        return result[0]

    def get_first_row(self, query: str) -> Any:
        self.cursor.execute(query)
        result = self.cursor.fetchone()
        if not result:
            return None
        return result

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        if exc_tb is None:
            self.connector.commit()
        else:
            self.connector.rollback()
        self.cursor.close()
        self.connector.close()
