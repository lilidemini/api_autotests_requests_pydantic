from enum import StrEnum


CLID = '12345'
CLID_SERVER_LOG = f'get partner clid, clid from server: {CLID}'
CLID_SESSION_LOG = f'get partner clid, clid from session storage: {CLID}'
BEELINE_CLID = 11194482
SET_CLID_DATA = f'set new partner clid: {CLID}'
CLID_VID = '6411643-2'

TEST_gCLID = 'testtesttesttest'


class PartnerLocalStorageValues(StrEnum):
    CLID = 'yandexGames_clid'
    GCLID = 'yandexGames_gclid'
