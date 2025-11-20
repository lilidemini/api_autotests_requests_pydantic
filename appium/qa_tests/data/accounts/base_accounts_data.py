from dataclasses import dataclass, InitVar

from data.accounts.tus2_const import PassportEnv
from utilities.common.decrypt import decrypt_string


@dataclass
class BaseAccount:
    login: str
    password: str

    def __str__(self):
        return self.login

    def __repr__(self):
        return self.login

    @property
    def decrypted_password(self):
        return decrypt_string(self.password)


@dataclass(repr=False)
class YandexAccount(BaseAccount):
    username: str = None
    email: str = None
    max_age: int = None

    is_tus2: bool = False
    uid_test: int = None
    uid_prod: int = None

    env: PassportEnv = None

    _uid: InitVar[int] = None  # опциональное поле для удобства при создании аккаунтов "на лету"

    def __post_init__(self, _uid: int):
        if not _uid:
            return
        if self.env == PassportEnv.TESTING:
            self.uid_test = _uid
        else:
            self.uid_prod = _uid

    @property
    def uid(self) -> int:
        return self.uid_test if self.env == PassportEnv.TESTING else self.uid_prod


@dataclass(repr=False)
class XsollaAccount(BaseAccount):
    username: str = None


@dataclass(repr=False)
class YangoAccount(BaseAccount):
    phone_test: str
    phone_prod: str
    uid_test: int
    uid_prod: int
    email: str = None

    env: PassportEnv = None

    @property
    def uid(self) -> int:
        return self.uid_test if self.env == PassportEnv.TESTING else self.uid_prod

    @property
    def phone(self) -> str:
        return self.phone_test if self.env == PassportEnv.TESTING else self.phone_prod
