from config import conf

from startrek_client import Startrek


class STClient:
    """Клиент для работы с API Startrek"""

    def __init__(self, default_queue="DIFACETEST"):
        self.useragent = "di_autotests"
        self.token = conf.st_token
        self.default_queue = default_queue
        self.client = Startrek(
            useragent=self.useragent, token=self.token, default_queue=default_queue
        )
