from enum import StrEnum


class PassportEnv(StrEnum):
    TESTING = 'test'  # для аккаунтов в тестовом окружении Паспорта
    PRODUCTION = 'prod'  # для аккаунтов в production-окружении Паспорта


class AccountType(StrEnum):
    TEMPORARY = 'temporary'  # временный аккаунт со сроком жизни 1 день
    REGRESS = 'regress'  # временный аккаунт со сроком жизни 1 месяц
    PERMANENT = 'permanent'  # постоянный аккаунт
