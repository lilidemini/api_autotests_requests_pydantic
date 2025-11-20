from abc import ABC, abstractmethod
from tvm2 import TVM2
from tvmauth import BlackboxTvmId

from data.infra_const import HEADER_SERVICE_TICKET


# source: https://a.yandex-team.ru/arcadia/games/admin/libs/tvm/tvm.py
class TvmBaseClient(ABC):
    def get_tvm_headers(self, dst, src=None):
        ticket = self.get_tickets(dst=dst, src=src)
        return {HEADER_SERVICE_TICKET: ticket}

    @abstractmethod
    def get_tickets(self, dst, src=None):
        pass

    @abstractmethod
    def ping(self):
        pass


class TvmApiClient(TvmBaseClient):
    def __init__(self, config: dict, destinations: dict = None):
        assert config['secret'], f'Не был передан секрет для TVM app {config["self"]}'
        self.__tvm = TVM2(
            client_id=config['self'],
            secret=config['secret'],
            blackbox_client=BlackboxTvmId.Test,  # will not be used in any case
        )

        self.__dsts = destinations or {}

    def ping(self):
        pass

    #
    # Only single dst is supported
    #
    def get_tickets(self, dst, src=None):
        if isinstance(dst, str) and not dst.isdigit():
            dst_id = self.__dsts.get(dst)
            if not dst_id:
                raise RuntimeError(f'Unknown destination: {dst}')
            dst = dst_id

        resp = self.__tvm.get_service_tickets(dst)
        return resp[dst]
