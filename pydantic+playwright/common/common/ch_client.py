from clickhouse_driver import connect as ch_connect
from clickhouse_driver.dbapi.cursor import Cursor as ChCursor
from common.common.db_client import DbClient
from config import conf


class CHClient(DbClient):
    """Клиент для работы с ClickHouse"""

    def __init__(self, cursor_factory=None):
        super().__init__(cursor_factory=cursor_factory)
        self.connection_string = conf.ch_connection_string
        self.cursor_factory = cursor_factory

    def __enter__(self):
        self.connector = ch_connect(self.connection_string, secure=True, verify=True)
        self._cursor = self.connector.cursor(cursor_factory=self.cursor_factory)
        return self

    @property
    def cursor(self) -> ChCursor:
        return self._cursor

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.cursor.close()
        self.connector.close()
