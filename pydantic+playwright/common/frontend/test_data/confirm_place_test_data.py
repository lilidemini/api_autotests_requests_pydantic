from enum import Enum

from config import conf

RU_BOT_STEPS = [
    "Откройте настройки канала",
    "Перейдите в\xa0раздел «Администраторы» и\xa0нажмите «Добавить администратора»",
    "Найдите в\xa0поиске бота Яндекса по\xa0запросу {bot_name} и\xa0выберите его",
    "Нажмите «Готово»",
    "Убедитесь, что бот появился в\xa0списке администраторов",
    "Подтвердите действие",
]
RU_CODE_STEPS = [
    "Скопируйте код",
    "Откройте настройки канала и нажмите «Изм.» в правом верхнем углу",
    "Добавьте скопированный код в описание и нажмите «Готово» в правом верхнем углу",
    "Убедитесь, что код появился в описании канала",
    "Подтвердите действие",
]
RU_SPECIAL_CODE_STEPS = [
    "Скопируйте специальный код",
    "Разместите этот код на любой странице вашей площадки",
    "Укажите URL страницы, на которой вы разместили специальный код",
    "Подтвердите действие",
]

EN_BOT_STEPS = [
    "Open the channel settings",
    "Go to «Administrators» and click «Add administrator»",
    "Find the Yandex bot by searching for {bot_name} and select it",
    "Click «Done»",
    "Check that the bot is in the list of administrators",
    "Confirm action",
]
EN_CODE_STEPS = [
    "Copy code",
    "Open the channel settings and click «Edit» in the upper-right corner",
    "Add the copied code to the description and click «Done» in the upper-right corner",
    "Check that the code is in the channel description",
    "Confirm action",
]
EN_SPECIAL_CODE_STEPS = [
    "Copy special code",
    "Post this code on any page of your place",
    "Enter the URL of the page where you have posted the special code",
    "Confirm action",
]


class ConfirmPlaceData(Enum):
    RU = dict(
        confirm_place="Подтвердите права доступа к «{place_name}»",
        description="Процесс полностью автоматизирован и не займёт много времени.",
        confirm_types=["Бот Яндекса", "Код в\xa0описании канала"],
        confirm_time=["до 2 минут"] * 2,
        bot_confirm_rights="Вы можете забрать у бота права администратора, "
        "но для подтверждения прав доступа бот должен "
        "находиться в списке администраторов.",
        bot_confirm_can_do="Бот не будет отправлять/удалять сообщения, "
        "менять название или описание канала, блокировать "
        "пользователей или добавлять других администраторов.",
        screen_example="Пример экрана",
        steps=RU_SPECIAL_CODE_STEPS,
        bot_steps=RU_BOT_STEPS,
        code_steps=RU_CODE_STEPS,
        confirm_button="Подтвердить",
    )
    EN = dict(
        confirm_place="Confirm access rights to «{place_name}»",
        description="The process is fully automated and does not take much time.",
        confirm_types=["Yandex bot", "Сode in the channel description"],
        confirm_time=["up to 2 minutes"] * 2,
        bot_confirm_rights="You can revoke administrator rights from the bot, "
        "but it must be in the list of administrators "
        "to confirm access rights.",
        bot_confirm_can_do="The bot will not send or delete messages, "
        "change the channel name or description, "
        "block users, or add other administrators.",
        screen_example="Screen example",
        steps=EN_SPECIAL_CODE_STEPS,
        bot_steps=EN_BOT_STEPS,
        code_steps=EN_CODE_STEPS,
        confirm_button="Confirm",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.confirm_place = self.result["confirm_place"]
        self.description = self.result["description"]
        self.confirm_types = self.result["confirm_types"]
        self.confirm_time = self.result["confirm_time"]
        self.bot_confirm_rights = self.result["bot_confirm_rights"]
        self.bot_confirm_can_do = self.result["bot_confirm_can_do"]
        self.screen_example = self.result["screen_example"]
        self.steps = self.result["steps"]
        self.bot_steps = self.result["bot_steps"]
        self.code_steps = self.result["code_steps"]
        self.confirm_button = self.result["confirm_button"]


class ConfirmPlaceTestData:
    def __init__(self, lang: str) -> None:
        self.confirm_place_data = ConfirmPlaceData[lang.upper()]
        self.bot_name = (
            "yandex_ad_network_bot" if conf.is_pb else "yandex_distribution_bot"
        )
