from enum import StrEnum

from common.places.models import CheckOwnershipModel
from common.registration.models import TypePlace

TEST_IMAGE = "test_image.png"
WRONG_VALUE = "wrong"
WRONG_ID = 999
NOT_CHECKED = "not_checked"


class ErrorMessages(StrEnum):
    WRONG_INN = (
        "Мы не смогли определить ИНН по введенным данным, проверьте их корректность"
    )
    WRONG_COUNTRY = "Country not found"
    WRONG_FORM_TYPE = "Значения {form_type} нет среди допустимых вариантов."
    WRONG_BIC = "Не удается найти банк по БИК."
    WRONG_ACCOUNT_NUMBER = (
        " Недопустимое число цифр. БИК и номер счета не соответствуют друг другу. "
        "Пожалуйста, проверьте опечатки. Укажите, пожалуйста, корректный лицевой счёт физического лица, "
        "к которому привязана дебетовая карта Укажите, пожалуйста, рублёвый счет"
    )
    WRONG_DOCUMENT_TYPE = (
        'Недопустимый первичный ключ "{value}" - объект не существует.'
    )
    USER_ALREADY_IN_DI = "User already in DI"
    WRONG_EXISTS = "Field 'id' expected a number but got '{uid}'."
    FIELD_REQUIRED = "Это поле не может быть пустым."
    APPFORM_ALREADY_SUBMIT = "Анкета уже отправлена"
    NO_DATA = "Страница не найдена."
    FAILED_TO_RESEND = "Failed to resend place"
    NO_PERMISSIONS = "У вас недостаточно прав для выполнения данного действия."
    VK_AUTH = "401 Client Error: Unauthorized for url: https://oauth.vk.ru/access_token"
    YOUTUBE_AUTH = (
        "400 Client Error: Bad Request for url: https://oauth2.googleapis.com/token"
    )


TELEGRAM_TEST_GROUP = CheckOwnershipModel(
    type_place=TypePlace.TELEGRAM, link="t.me/di_auto_check_tg_group", code="test_code"
)
