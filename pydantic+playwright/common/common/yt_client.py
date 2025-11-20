from typing import Any

from config import conf

from yt.wrapper import YtClient
from yt.wrapper.ypath import TablePath


class YTClient:
    """Клиент для работы с YT"""

    def __init__(self):
        self._client = YtClient(
            proxy="hahn", config={"backend": "rpc", "token": conf.yt_token}
        )

    @property
    def client(self):
        return self._client

    def read_table(self, yt_dir, structure=None, **kwargs) -> list[str, ...]:
        table_path = TablePath(yt_dir)

        def filters(row: Any) -> bool:
            return row.clid not in (None, 0, "0", "") if hasattr(row, "clid") else True

        return [
            row
            for row in self.client.read_table_structured(table_path, structure)
            if filters(row)
        ]

    def get_latest_n_tables(self, path: str, n_tables: int) -> list[str, ...]:
        return [
            str(path)
            for path in self.client.search(
                root=path,
                node_type=["table"],
                map_node_order=lambda path, object_: sorted(object_, reverse=True),
            )
        ][:n_tables]
