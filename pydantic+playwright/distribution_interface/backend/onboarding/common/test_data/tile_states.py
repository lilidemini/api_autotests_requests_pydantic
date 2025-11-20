from enum import Enum

from common.onboarding.common.models import (
    LinkActionParams,
    ReferralActionParams,
    ServiceModel,
    TileStatesAction,
    TileStatesHowTo,
    TileStatesStates,
    Tools,
    ToolsModel,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)


class CommonTileStates(Enum):
    CONFIRMING_CHECK_RU = TileStatesStates(
        caption="Подтверждение прав доступа на",
        description="",
        disabled=False,
        slug="confirming_check",
        user_specific_param={},
    )
    CONFIRMING_CHECK_EN = TileStatesStates(
        caption="Confirm access rights to",
        description="",
        disabled=False,
        slug="confirming_check",
        user_specific_param={},
    )
    PARTNER_PROGRAMS_RU = TileStatesStates(
        caption="Партнерские программы",
        description="",
        disabled=True,
        hint="Инструмент монетизации будет доступен после заключения договора",
        slug="partner_programs",
        user_specific_param={},
    )
    PARTNER_PROGRAMS_EN = TileStatesStates(
        caption="Partner programs",
        description="",
        disabled=True,
        hint="The monetization tool will be available after the conclusion of the contract",
        slug="partner_programs",
        user_specific_param={},
    )
    ADD_PLACE_INFO_RU = TileStatesStates(
        caption="Выберите программу и получите инструменты монетизации: ссылки, виджеты или промокоды",
        description="",
        disabled=True,
        hint="Инструмент монетизации будет доступен после заключения договора",
        slug="add_place_info_tile",
        user_specific_param={},
    )
    ADD_PLACE_INFO_EN = TileStatesStates(
        caption="Select a program and get monetization tools: links, widgets or promo codes",
        description="",
        disabled=True,
        hint="The monetization tool will be available after the conclusion of the contract",
        slug="add_place_info_tile",
        user_specific_param={},
    )
    TOOL_PLACE_RU = TileStatesStates(
        caption="Разместите инструмент монетизации и начните зарабатывать",
        description="",
        disabled=False,
        slug="tool_placing_call",
        user_specific_param={},
        action=TileStatesAction(
            caption="Инструмент размещен, давайте дальше",
            goal="set_tool_placed",
            not_ready=False,
            params={},
        ),
    )
    TOOL_PLACE_EN = TileStatesStates(
        caption="Place a monetization tool and start earning",
        description="",
        disabled=False,
        slug="tool_placing_call",
        user_specific_param={},
        action=TileStatesAction(
            caption="The tool is placed, let's move on",
            goal="set_tool_placed",
            not_ready=False,
            params={},
        ),
    )
    TOOL_PLACE_EN_UI = TileStatesStates(
        caption="Place a monetization tool and start making money",
        slug="tool_placing_call",
        action=TileStatesAction(
            caption="The tool has been placed. What’s next?",
        ),
    )
    AUDI_ACTION_RU = TileStatesStates(
        caption="Сводка",
        description="",
        disabled=False,
        slug="audi_actions",
        user_specific_param={},
    )
    AUDI_ACTION_EN = TileStatesStates(
        caption="Summary",
        description="",
        disabled=False,
        slug="audi_actions",
        user_specific_param={},
    )
    FILLING_ANKETA_TRIAL_RU = TileStatesStates(
        caption="Площадка одобрена - заполните анкету",
        description="Нам нужно еще немного информации: на кого оформить договор и куда переводить вознаграждение. "
        "\n\nВы можете работать в тестовом режиме, но не затягивайте. Если не заключить договор, "
        "всё заработанное вознаграждение сгорит через полгода после регистрации.",
        disabled=False,
        slug="filling_anketa_trial",
        user_specific_param={},
        action=TileStatesAction(
            caption="Заполнить анкету",
            goal="filling_anketa",
            not_ready=False,
            params={},
        ),
    )
    FILLING_ANKETA_TRIAL_EN = TileStatesStates(
        caption="The site is approved - fill out the application form",
        description="We need some more information: who to sign the contract for and where to transfer the "
        "remuneration. \n\nYou can work in test mode, but do not delay. If you do not sign a contract,"
        " all the earned remuneration will burn out six months after registration.",
        disabled=False,
        slug="filling_anketa_trial",
        user_specific_param={},
        action=TileStatesAction(
            caption="Fill out the application form",
            goal="filling_anketa",
            not_ready=False,
            params={},
        ),
    )
    FILLING_ANKETA_TRIAL_EN_UI = TileStatesStates(
        caption="The site is approved - fill out the application form",
        description="We need some more information: who to sign the contract for and where to transfer the "
        "remuneration. \n\nYou can work in test mode, but do not delay. If you do not sign a contract,"
        " all the earned remuneration will burn out six months after registration.",
        disabled=False,
        slug="filling_anketa_trial",
        user_specific_param={},
        action=TileStatesAction(
            caption="Fill out form",
            goal="filling_anketa",
            not_ready=False,
            params={}
        ),
    )
    FILLING_ANKETA_RU = TileStatesStates(
        caption="Площадка одобрена - заполните анкету",
        description="Нам нужно еще немного информации: на кого оформить договор и куда переводить вознаграждение.",
        disabled=False,
        slug="filling_anketa",
        user_specific_param={},
        action=TileStatesAction(
            caption="Заполнить анкету",
            goal="filling_anketa",
            not_ready=False,
            params={},
        ),
    )
    FILLING_ANKETA_EN = TileStatesStates(
        caption="The site is approved - fill out the application form",
        description="We need some more information: "
        "who to sign the contract for and where to transfer the remuneration. ",
        disabled=False,
        slug="filling_anketa",
        user_specific_param={},
        action=TileStatesAction(
            caption="Fill out the application form",
            goal="filling_anketa",
            not_ready=False,
            params={},
        ),
    )
    FILLING_ANKETA_EN_UI = TileStatesStates(
        caption="The site is approved - fill out the application form",
        description="We need some more information: "
        "who to sign the contract for and where to transfer the remuneration. ",
        slug="filling_anketa",
        action=TileStatesAction(
            caption="Fill out form",
            params={}
        ),
    )
    DOCS_CHECKING_RU = TileStatesStates(
        caption="Документы на проверке",
        description="Проверим в течение 2-14 рабочих дней.",
        disabled=False,
        slug="docs_checking",
        user_specific_param={},
    )
    DOCS_CHECKING_EN = TileStatesStates(
        caption="Documents under review",
        description="We will check it within 2-14 business days.",
        disabled=False,
        slug="docs_checking",
        user_specific_param={},
    )
    AUDI_ACTIONS_INFO_RU = TileStatesStates(
        caption="Договор заключён — всё готово для работы",
        description="Все документы оформлены! Теперь вы сможете получать вознаграждение, когда будет накоплена "
        "сумма, превышающая 300 ₽.",
        disabled=False,
        slug="audi_actions_info",
        user_specific_param={},
    )
    AUDI_ACTIONS_INFO_EN = TileStatesStates(
        caption="The contract is concluded — everything is ready for work",
        description="All documents are issued! "
        "Now you will be able to receive a reward when the amount exceeding\n300 ₽ is accumulated.",
        disabled=False,
        slug="audi_actions_info",
        user_specific_param={},
    )
    CHOOSE_SERVICE_RU = TileStatesStates(
        caption="Зарабатывайте с нашими программами",
        description="",
        disabled=False,
        slug="choose_service",
        user_specific_param={},
    )
    CHOOSE_SERVICE_EN = TileStatesStates(
        caption="Earn money with our programs",
        description="",
        disabled=False,
        slug="choose_service",
        user_specific_param={},
    )
    PLACE_ON_MODERATION_RU = TileStatesStates(
        caption="Площадка на проверке",
        description="Проверка займет не более 1 дня.",
        disabled=False,
        slug="place_on_moderation",
        user_specific_param={},
    )
    PLACE_ON_MODERATION_EN = TileStatesStates(
        caption="Place on moderation",
        description="The verification will take no more than 1 day.",
        disabled=False,
        slug="place_on_moderation",
        user_specific_param={},
    )
    HOW_TO_RU = TileStatesHowTo(
        title="Как маркировать рекламу",
        description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно: \n1. Зайти в раздел «Маркировка», "
        "нажать на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. "
        "В рекламном креативе указать пометку «Реклама», наименование и ИНН: ИНН рекламодателя, "
        "токен «erid:ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов каждого креатива"
        " в разделе «Маркировка».",
    )
    HOW_TO_EN = TileStatesHowTo(
        title="How to label ads",
        description="If you consider the creative where this tool is used to be advertising, you can register it in"
        " the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a token in "
        "the Yandex ORD» button and fill in all the necessary fields.\n2. In the advertising creative, "
        "specify the mark «Advertising», the name and TIN of the advertiser, the token «erid:XXXXXX».\n"
        "3. Fill in monthly data on the number of impressions of each creative in the"
        " «Advertising labeling» section.",
    )
    HOW_TO_TAXI_RU = TileStatesHowTo(
        title="Как маркировать рекламу",
        description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно: \n1. Зайти в раздел «Маркировка», "
        "нажать на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. "
        'В рекламном креативе указать пометку «Реклама», ООО "Яндекс.Такси" и ИНН: 7704340310 '
        "рекламодателя, токен «erid:ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов "
        "каждого креатива в разделе «Маркировка».",
    )
    HOW_TO_TAXI_EN = TileStatesHowTo(
        title="How to label ads",
        description="If you consider the creative where this tool is used to be advertising, you can register it in"
        " the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a token in the"
        " Yandex ORD» button and fill in all the necessary fields.\n2. In the advertising creative, "
        "specify the mark «Advertising», the name and TIN of the advertiser, the token «erid:XXXXXX».\n"
        "3. Fill in monthly data on the number of impressions of each creative in the "
        "«Advertising labeling» section.",
    )
    HOW_TO_GAMES_RU = TileStatesHowTo(
        title="Как маркировать рекламу",
        description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно: \n1. Зайти в раздел «Маркировка», "
        "нажать на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. "
        'В рекламном креативе указать пометку «Реклама», ООО "Яндекс" и ИНН: 7736207543 рекламодателя, '
        "токен «erid:ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов "
        "каждого креатива в разделе «Маркировка».",
    )
    HOW_TO_GAMES_EN = TileStatesHowTo(
        title="How to label ads",
        description="If you consider the creative where this tool is used to be advertising, you can register it in"
        " the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a token in "
        "the Yandex ORD» button and fill in all the necessary fields.\n2. In the advertising creative, "
        "specify the mark «Advertising», the name and TIN of the advertiser, the token «erid:XXXXXX».\n"
        "3. Fill in monthly data on the number of impressions of each creative in the "
        "«Advertising labeling» section.",
    )
    HOW_TO_EDA_RU = TileStatesHowTo(
        title="Как маркировать рекламу",
        description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно: \n1. Зайти в раздел «Маркировка», "
        "нажать на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. "
        'В рекламном креативе указать пометку «Реклама», ООО "Яндекс.Еда" и ИНН: 9705114405'
        " рекламодателя, токен «erid:ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве "
        "показов каждого креатива в разделе «Маркировка».",
    )
    HOW_TO_EDA_EN = TileStatesHowTo(
        title="How to label ads",
        description="If you consider the creative where this tool is used to be advertising, you can register it in"
        " the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a token in "
        "the Yandex ORD» button and fill in all the necessary fields.\n2. In the advertising creative, "
        "specify the mark «Advertising», the name and TIN of the advertiser, the token «erid:XXXXXX».\n"
        "3. Fill in monthly data on the number of impressions of each creative in the "
        "«Advertising labeling» section.",
    )


class MarketTileStates(Enum):
    PARTNER_LINKS_MARKET_RU = TileStatesStates(
        caption="Разместите ссылку и зарабатывайте с заказов",
        description="Выберите товар или категорию, создайте уникальную ссылку и разместите "
        "на своей площадке. Вы получите вознаграждение за пользователей, "
        "которые перейдут по вашей ссылке и оформят заказ.",
        slug="partner_links_market",
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_market",
            not_ready=False,
            short_caption="Ссылки",
            params={},
        ),
    )
    PARTNER_LINKS_MARKET_EN = TileStatesStates(
        caption="Post the link and earn from orders",
        description="Select a product or category, create a unique link and place it on your site. "
        "You will receive a reward for users who follow your link and place an order.",
        slug="partner_links_market",
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_market",
            not_ready=False,
            short_caption="Links",
            params={},
        ),
    )
    PARTNER_LINKS_MARKET_WITH_SERVICE_RU = TileStatesStates(
        caption="Разместите ссылку и зарабатывайте с заказов",
        description="Выберите товар или категорию, создайте уникальную ссылку и разместите на своей площадке. Вы "
        "получите вознаграждение за пользователей, которые перейдут по вашей ссылке и оформят заказ.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        slug="partner_links_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_market",
            not_ready=False,
            short_caption="Ссылки",
            params={},
        ),
    )
    PARTNER_LINKS_MARKET_WITH_SERVICE_EN = TileStatesStates(
        caption="Post the link and earn from orders",
        description="Select a product or category, create a unique link and place it on your site. "
        "You will receive a reward for users who follow your link and place an order.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        slug="partner_links_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_market",
            not_ready=False,
            short_caption="Links",
            params={},
        ),
    )
    WIDGETS_MARKET_RU = TileStatesStates(
        caption="Разместите виджет с товарами и зарабатывайте с заказов",
        description="Вы получите вознаграждение за пользователей, "
        "которые перейдут по вашему виджету и оформят заказ.",
        slug="widgets_market",
        action=TileStatesAction(
            caption="Создать Виджет",
            goal="create_widgets_market",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGETS_MARKET_EN = TileStatesStates(
        caption="Place a widget with products and earn money from orders",
        description="You will receive a reward for users who click on your widget and place an order.",
        slug="widgets_market",
        action=TileStatesAction(
            caption="Create Widget",
            goal="create_widgets_market",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    WIDGETS_MARKET_WITH_SERVICE_RU = TileStatesStates(
        caption="Разместите виджет с товарами и зарабатывайте с заказов",
        description="Вы получите вознаграждение за пользователей, "
        "которые перейдут по вашему виджету и оформят заказ.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        slug="widgets_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать Виджет",
            goal="create_widgets_market",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGETS_MARKET_WITH_SERVICE_EN = TileStatesStates(
        caption="Place a widget with products and earn money from orders",
        description="You will receive a reward for users who click on your widget and place an order.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        slug="widgets_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create Widget",
            goal="create_widgets_market",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    PROMOCODE_MARKET_RU = TileStatesStates(
        caption="Создайте свой промокод",
        description="Вы получите вознаграждение за продажи товаров по вашему промокоду.",
        slug="promocods_market",
        action=TileStatesAction(
            caption="Создать промокод",
            goal="create_promocods_market",
            not_ready=False,
            short_caption="Промокоды",
            params={},
        ),
    )
    PROMOCODE_MARKET_EN = TileStatesStates(
        caption="Create your promocode",
        description="You will receive a reward for selling products using your promo code.",
        slug="promocods_market",
        action=TileStatesAction(
            caption="Create promocode",
            goal="create_promocods_market",
            not_ready=False,
            short_caption="Promocodes",
            params={},
        ),
    )
    PROMOCODE_MARKET_WITH_SERVICE_RU = TileStatesStates(
        caption="Создайте свой промокод",
        description="Вы получите вознаграждение за продажи товаров по вашему промокоду.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        slug="promocods_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать промокод",
            goal="create_promocods_market",
            not_ready=False,
            short_caption="Промокоды",
            params={},
        ),
    )
    PROMOCODE_MARKET_WITH_SERVICE_EN = TileStatesStates(
        caption="Create your promocode",
        description="You will receive a reward for selling products using your promo code.",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        slug="promocods_market",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create promocode",
            goal="create_promocods_market",
            not_ready=False,
            short_caption="Promocodes",
            params={},
        ),
    )
    STUDYING_MARKET_WITH_SERVICE_RU = TileStatesStates(
        caption="Обучающие видео маркета",
        description="",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        slug="studying_market",
        user_specific_param={},
    )
    STUDYING_MARKET_WITH_SERVICE_EN = TileStatesStates(
        caption="Studying market videos",
        description="",
        disabled=False,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        slug="studying_market",
        user_specific_param={},
    )
    ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU = TileStatesStates(
        caption="Используйте артикул",
        description="Скопируйте и опубликуйте партнерский артикул, при поиске на маркете по артикулу пользователь "
        "будет попадать на карточку товара, а вы будете получать вознаграждение от стоимости заказа.",
        disabled=False,
        slug="article_number_market",
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить артикул",
            goal="get_the_article_number",
            not_ready=False,
            short_caption="Артикулы",
            params={},
        ),
    )
    ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN = TileStatesStates(
        caption="Use the article number",
        description="Copy and publish the partner article, when searching on the market for the article, the user "
        "will be shown on the product card, and you will receive a reward from the cost of the order.",
        disabled=False,
        slug="article_number_market",
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        user_specific_param={},
        action=TileStatesAction(
            caption="Get the article number",
            goal="get_the_article_number",
            not_ready=False,
            short_caption="Article numbers",
            params={},
        ),
    )
    ARTICLE_NUMBER_MARKET_RU = TileStatesStates(
        caption="Используйте артикул",
        description="Скопируйте и опубликуйте партнерский артикул, при поиске на маркете по артикулу пользователь "
        "будет попадать на карточку товара, а вы будете получать вознаграждение от стоимости заказа.",
        slug="article_number_market",
        action=TileStatesAction(
            caption="Получить артикул",
            goal="get_the_article_number",
            not_ready=False,
            short_caption="Артикулы",
            params={},
        ),
    )
    ARTICLE_NUMBER_MARKET_EN = TileStatesStates(
        caption="Use the article number",
        description="Copy and publish the partner article, when searching on the market for the article, the user will"
        " be shown on the product card, and you will receive a reward from the cost of the order.",
        slug="article_number_market",
        action=TileStatesAction(
            caption="Get the article number",
            goal="get_the_article_number",
            not_ready=False,
            short_caption="Article numbers",
            params={},
        ),
    )
    MARKET_REFERRAL_PROGRAM_RU = TileStatesStates(
        caption="Пригласите партнера в партнерскую сеть Маркета (Яндекс.Дистрибуция)",
        description="Вы получите вознаграждение от доходов партнеров, которые перешли по вашей ссылке "
        "и начали работать с партнерской сетью Маркета.",
        hint="Инструмент монетизации скоро будет доступен",
        disabled=True,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="ru"
        ).title,
        slug="market_referral_program_order",
        user_specific_param={},
        action=TileStatesAction(
            caption="Подключить реферальную программу",
            goal="connect_the_referral_program",
            not_ready=True,
            short_caption="Реферальная программа",
            params={},
        ),
    )
    MARKET_REFERRAL_PROGRAM_EN = TileStatesStates(
        caption="Invite a partner to the Yandex Market partner network (Yandex.Distribution)",
        description="You will receive a reward from the income of partners who clicked on your "
        "link and started working with the affiliate network of the Market.",
        hint="The monetization tool will be available coming soon",
        disabled=True,
        service=Service.MARKET.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.MARKET, lang="en"
        ).title,
        slug="market_referral_program_order",
        user_specific_param={},
        action=TileStatesAction(
            caption="Connect the referral program",
            goal="connect_the_referral_program",
            not_ready=True,
            short_caption="Referral program",
            params={},
        ),
    )


class TravelTileStates(Enum):
    BANNERS_RU = TileStatesStates(
        caption="Баннеры",
        description="Добавьте в контент сайта нашу партнерскую ссылку в виде баннера. "
        "Вы можете выбрать готовый дизайн или предложить менеджеру свой вариант креатива.",
        slug="banners_travel",
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/DwDZR7iWWgQpCg"),
        ),
    )
    BANNERS_EN = TileStatesStates(
        caption="Banners",
        description="Add our partner link in the form of a banner to the site content. "
        "You can choose a ready-made design or offer your creative option to the manager.",
        slug="banners_travel",
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/DwDZR7iWWgQpCg"),
        ),
    )
    BANNERS_WITH_SERVICE_RU = TileStatesStates(
        caption="Баннеры",
        description="Добавьте в контент сайта нашу партнерскую ссылку в виде баннера. "
        "Вы можете выбрать готовый дизайн или предложить менеджеру свой вариант креатива.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="banners_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/DwDZR7iWWgQpCg"),
        ),
    )
    BANNERS_WITH_SERVICE_EN = TileStatesStates(
        caption="Banners",
        description="Add our partner link in the form of a banner to the site content. "
        "You can choose a ready-made design or offer your creative option to the manager.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="banners_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/DwDZR7iWWgQpCg"),
        ),
    )
    PARTNER_LINKS_RU = TileStatesStates(
        caption="Партнерская ссылка",
        description="Создайте свою партнерскую ссылку на предложения Яндекс Путешествий. Встройте ссылку в контент "
        "страницы и получайте вознаграждение за бронирования пользователей, перешедших по ссылке.",
        slug="partner_links_travel",
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_travel",
            not_ready=False,
            short_caption="Ссылки",
            params={},
        ),
    )
    PARTNER_LINKS_EN = TileStatesStates(
        caption="Partner link",
        description="Create your own affiliate link to Yandex Travel offers. Embed the "
        "link in the content of the page and get rewarded for booking users who clicked on the link.",
        slug="partner_links_travel",
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_travel",
            not_ready=False,
            short_caption="Links",
            params={},
        ),
    )
    PARTNER_LINKS_WITH_SERVICE_RU = TileStatesStates(
        caption="Партнерская ссылка",
        description="Создайте свою партнерскую ссылку на предложения Яндекс Путешествий. Встройте ссылку в контент "
        "страницы и получайте вознаграждение за бронирования пользователей, перешедших по ссылке.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="partner_links_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_travel",
            not_ready=False,
            short_caption="Ссылки",
            params={},
        ),
    )
    PARTNER_LINKS_WITH_SERVICE_EN = TileStatesStates(
        caption="Partner link",
        description="Create your own affiliate link to Yandex Travel offers. Embed the link in the"
        " content of the page and get rewarded for booking users who clicked on the link.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="partner_links_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_travel",
            not_ready=False,
            short_caption="Links",
            params={},
        ),
    )
    WIDGETS_RU = TileStatesStates(
        caption="Виджеты",
        description="Разместите подходящий вам тип виджета с отелями и получайте вознаграждения за пользователей,"
        " которые перейдут по нему и совершат бронирование.",
        slug="widgets_travel",
        action=TileStatesAction(
            caption="Создать виджет с отелями",
            goal="create_widget_with_hotels",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGETS_EN = TileStatesStates(
        caption="Widgets",
        description="Place the type of widget with hotels that suits you and "
        "get rewards for users who click on it and make a reservation.",
        slug="widgets_travel",
        action=TileStatesAction(
            caption="Create a widget with hotels",
            goal="create_widget_with_hotels",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    WIDGETS_WITH_SERVICE_RU = TileStatesStates(
        caption="Виджеты",
        description="Разместите подходящий вам тип виджета с отелями и получайте вознаграждения за пользователей, "
        "которые перейдут по нему и совершат бронирование.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="widgets_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать виджет с отелями",
            goal="create_widget_with_hotels",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGETS_WITH_SERVICE_EN = TileStatesStates(
        caption="Widgets",
        description="Place the type of widget with hotels that suits you and get "
        "rewards for users who click on it and make a reservation.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="widgets_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create a widget with hotels",
            goal="create_widget_with_hotels",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    PROMOCODES_RU = TileStatesStates(
        caption="Промокоды",
        description="Дайте возможность своей аудитории бронировать отели выгодно. "
        "Оставьте заявку на получение промокодов для вашей площадки.",
        slug="promo_codes_travel",
        action=TileStatesAction(
            caption="Получить промокод",
            goal="href",
            not_ready=False,
            short_caption="Промокоды",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PROMOCODES_EN = TileStatesStates(
        caption="Promo codes",
        description="Enable your audience to book hotels profitably. "
        "Leave a request to receive promo codes for your site.",
        slug="promo_codes_travel",
        action=TileStatesAction(
            caption="Get a promo code",
            goal="href",
            not_ready=False,
            short_caption="Promo codes",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PROMOCODES_WITH_SERVICE_RU = TileStatesStates(
        caption="Промокоды",
        description="Дайте возможность своей аудитории бронировать отели выгодно. "
        "Оставьте заявку на получение промокодов для вашей площадки.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="promo_codes_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить промокод",
            goal="href",
            not_ready=False,
            short_caption="Промокоды",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PROMOCODES_WITH_SERVICE_EN = TileStatesStates(
        caption="Promo codes",
        description="Enable your audience to book hotels profitably. "
        "Leave a request to receive promo codes for your site.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="promo_codes_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Get a promo code",
            goal="href",
            not_ready=False,
            short_caption="Promo codes",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PROMOCODES_WITH_SERVICE_DISABLED_RU = TileStatesStates(
        caption="Промокоды",
        description="Дайте возможность своей аудитории бронировать отели выгодно. "
        "Оставьте заявку на получение промокодов для вашей площадки.",
        disabled=True,
        hint="Инструмент монетизации будет доступен после заключения договора",
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="promo_codes_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить промокод",
            goal="href",
            not_ready=True,
            short_caption="Промокоды",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PROMOCODES_WITH_SERVICE_DISABLED_EN = TileStatesStates(
        caption="Promo codes",
        description="Enable your audience to book hotels profitably. "
        "Leave a request to receive promo codes for your site.",
        disabled=True,
        hint="The monetization tool will be available after the conclusion of the contract",
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="promo_codes_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Get a promo code",
            goal="href",
            not_ready=True,
            short_caption="Promo codes",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_RU = TileStatesStates(
        caption="Партнерский API",
        description="Подключение к API дает возможность автоматизированно запрашивать информацию о отелях, "
        "доступных для бронирования на Яндекс Путешествиях. Вы отправляете HTTP запросы через API, "
        "получаете в ответ нужную информацию и вставляете на страницу.",
        hint="Инструмент монетизации будет доступен после заключения договора",
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить доступ к API",
            goal="href",
            not_ready=True,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_EN = TileStatesStates(
        caption="Partner API",
        description="Connecting to the API makes it possible to automatically request information about hotels "
        "available for booking on Yandex Travel. You send HTTP requests via the API, "
        "get the necessary information in response and paste it on the page.",
        hint="The monetization tool will be available after the conclusion of the contract",
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Get access to the API",
            goal="href",
            not_ready=True,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WO_HINT_RU = TileStatesStates(
        caption="Партнерский API",
        description="Подключение к API дает возможность автоматизированно запрашивать информацию о отелях, "
        "доступных для бронирования на Яндекс Путешествиях. Вы отправляете HTTP запросы через API, "
        "получаете в ответ нужную информацию и вставляете на страницу.",
        slug="partner_api_travel",
        action=TileStatesAction(
            caption="Получить доступ к API",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WO_HINT_EN = TileStatesStates(
        caption="Partner API",
        description="Connecting to the API makes it possible to automatically request information about hotels "
        "available for booking on Yandex Travel. You send HTTP requests via the API, "
        "get the necessary information in response and paste it on the page.",
        slug="partner_api_travel",
        action=TileStatesAction(
            caption="Get access to the API",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WITH_SERVICE_DISABLED_RU = TileStatesStates(
        caption="Партнерский API",
        description="Подключение к API дает возможность автоматизированно запрашивать информацию о отелях, "
        "доступных для бронирования на Яндекс Путешествиях. Вы отправляете HTTP запросы через API, "
        "получаете в ответ нужную информацию и вставляете на страницу.",
        disabled=True,
        hint="Инструмент монетизации будет доступен после заключения договора",
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить доступ к API",
            goal="href",
            not_ready=True,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WITH_SERVICE_DISABLED_EN = TileStatesStates(
        caption="Partner API",
        description="Connecting to the API makes it possible to automatically request information about hotels "
        "available for booking on Yandex Travel. You send HTTP requests via the API, "
        "get the necessary information in response and paste it on the page.",
        disabled=True,
        hint="The monetization tool will be available after the conclusion of the contract",
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Get access to the API",
            goal="href",
            not_ready=True,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WITH_SERVICE_NOT_DISABLED_RU = TileStatesStates(
        caption="Партнерский API",
        description="Подключение к API дает возможность автоматизированно запрашивать информацию о отелях, "
        "доступных для бронирования на Яндекс Путешествиях. Вы отправляете HTTP запросы через API, "
        "получаете в ответ нужную информацию и вставляете на страницу.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="ru"
        ).title,
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Получить доступ к API",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )
    PARTNER_API_WITH_SERVICE_NOT_DISABLED_EN = TileStatesStates(
        caption="Partner API",
        description="Connecting to the API makes it possible to automatically request information about hotels "
        "available for booking on Yandex Travel. You send HTTP requests via the API, "
        "get the necessary information in response and paste it on the page.",
        disabled=False,
        service=Service.TRAVEL.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TRAVEL, lang="en"
        ).title,
        slug="partner_api_travel",
        user_specific_param={},
        action=TileStatesAction(
            caption="Get access to the API",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="mailto:travel-distribution@yandex-team.ru"),
        ),
    )


class TaxiTileStates(Enum):
    WIDGET_WITH_SERVICE_RU = TileStatesStates(
        caption="Создайте ссылку на заказ такси",
        description="Установите ссылку или код туда, где пользователи ищут адрес или могут принять решение "
        "о поездке. Обычно ссылку или код размещают в разделе «Контакты» рядом с картой и адресом"
        " организации. Вы можете разместить виджет в любом месте, которое считаете подходящим.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="ru"
        ).title,
        slug="widgets_taxi",
        user_specific_param={},
        how_to=CommonTileStates.HOW_TO_TAXI_RU.value,
        action=TileStatesAction(
            caption="Создать ссылку на заказ",
            goal="create_widgets_taxi",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGET_WITH_SERVICE_EN = TileStatesStates(
        caption="Create a link to order a taxi",
        description="Set a link or code to where users are looking for an address or can make a decision about a trip."
        ' Usually the link or code is placed in the "Contacts" section next to the map and the '
        "address of the organization. You can place the widget anywhere you think is appropriate.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="en"
        ).title,
        slug="widgets_taxi",
        user_specific_param={},
        how_to=CommonTileStates.HOW_TO_TAXI_EN.value,
        action=TileStatesAction(
            caption="Create a link to an order",
            goal="create_widgets_taxi",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    WIDGET_RU = TileStatesStates(
        caption="Создайте ссылку на заказ такси",
        description="Установите ссылку или код туда, где пользователи ищут адрес или могут принять решение "
        "о поездке. Обычно ссылку или код размещают в разделе «Контакты» рядом с картой и адресом "
        "организации. Вы можете разместить виджет в любом месте, которое считаете подходящим.",
        slug="widgets_taxi",
        action=TileStatesAction(
            caption="Создать ссылку на заказ",
            goal="create_widgets_taxi",
            not_ready=False,
            short_caption="Виджеты",
            params={},
        ),
    )
    WIDGET_EN = TileStatesStates(
        caption="Create a link to order a taxi",
        description="Set a link or code to where users are looking for an address or can make a decision about a trip."
        ' Usually the link or code is placed in the "Contacts" section next to the map and the '
        "address of the organization. You can place the widget anywhere you think is appropriate.",
        slug="widgets_taxi",
        action=TileStatesAction(
            caption="Create a link to an order",
            goal="create_widgets_taxi",
            not_ready=False,
            short_caption="Widgets",
            params={},
        ),
    )
    CALC_TAXI_WITH_SERVICE_RU = TileStatesStates(
        caption="Дополнительно: API прогноза стоимости",
        description="Виджет можно подключить к API прогноза стоимости, чтобы пользователи видели у вас на "
        "сайте или в приложении примерную стоимость и время поездки до места назначения.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="ru"
        ).title,
        slug="api_calc_taxi",
        user_specific_param={},
        how_to=CommonTileStates.HOW_TO_TAXI_RU.value,
        action=TileStatesAction(
            caption="Получить ключ API",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="https://yandex.ru/dev/taxi/taxiapi/"),
        ),
    )
    CALC_TAXI_WITH_SERVICE_EN = TileStatesStates(
        caption="Additionally: cost forecast API",
        description="The widget can be connected to the cost forecast API so that users can see the approximate "
        "cost and travel time to the destination on your website or application.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="en"
        ).title,
        slug="api_calc_taxi",
        user_specific_param={},
        how_to=CommonTileStates.HOW_TO_TAXI_EN.value,
        action=TileStatesAction(
            caption="Get an API key",
            goal="href",
            not_ready=False,
            short_caption="API",
            params=LinkActionParams(link="https://yandex.ru/dev/taxi/taxiapi/"),
        ),
    )
    LINK_TO_APP_RU = TileStatesStates(
        caption="Создайте ссылку на приложение",
        description="Размещайте ссылки на установку приложения. Получайте вознаграждение за первые заказы "
        "пользователей после установки приложения Яндекс Go. "
        "Оплачиваются первые заказы в разных сервисах внутри Яндекс Go.",
        slug="link_to_app",
        action=TileStatesAction(
            caption="Создать ссылку на Яндекс Go",
            goal="create_link_to_application",
            not_ready=False,
            short_caption="Ссылки Яндекс Go",
            params={},
        ),
    )
    LINK_TO_APP_EN = TileStatesStates(
        caption="Create a link to the app",
        description="Place links to install the application. Get rewarded for the first orders of users after "
        "installing the Yandex Go app. The first orders in different services within Yandex Go are paid.",
        slug="link_to_app",
        action=TileStatesAction(
            caption="Create a link to the Yandex Go",
            goal="create_link_to_application",
            not_ready=False,
            short_caption="Yandex Go Links",
            params={},
        ),
    )
    LINK_TO_APP_WITH_SERVICE_RU = TileStatesStates(
        caption="Создайте ссылку на приложение",
        description="Размещайте ссылки на установку приложения. Получайте вознаграждение за первые заказы "
        "пользователей после установки приложения Яндекс Go. "
        "Оплачиваются первые заказы в разных сервисах внутри Яндекс Go.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="ru"
        ).title,
        slug="link_to_app",
        how_to=CommonTileStates.HOW_TO_TAXI_RU.value,
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать ссылку на Яндекс Go",
            goal="create_link_to_application",
            not_ready=False,
            short_caption="Ссылки Яндекс Go",
            params={},
        ),
    )
    LINK_TO_APP_WITH_SERVICE_EN = TileStatesStates(
        caption="Create a link to the app",
        description="Place links to install the application. Get rewarded for the first orders of users after "
        "installing the Yandex Go app. The first orders in different services within Yandex Go are paid.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="en"
        ).title,
        slug="link_to_app",
        how_to=CommonTileStates.HOW_TO_TAXI_EN.value,
        user_specific_param={},
        action=TileStatesAction(
            caption="Create a link to the Yandex Go",
            goal="create_link_to_application",
            not_ready=False,
            short_caption="Yandex Go Links",
            params={},
        ),
    )
    LINK_TO_APP_PRO_WITH_SERVICE_RU = TileStatesStates(
        caption="Ссылка на приложение Яндекс Про",
        description="Размещайте ссылки на установку приложения. Получайте вознаграждение за первые заказы водителей, "
        "установивших приложение по вашей ссылке.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="ru"
        ).title,
        slug="link_to_application_taxi_pro",
        how_to=CommonTileStates.HOW_TO_TAXI_RU.value,
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать ссылку на Яндекс Про",
            goal="create_link_to_application_taxi_pro",
            not_ready=False,
            short_caption="Ссылка Яндекс Про",
            params={},
        ),
    )
    LINK_TO_APP_PRO_WITH_SERVICE_EN = TileStatesStates(
        caption="Link to the Yandex Pro app",
        description="Place links to install the application. Get rewarded for the first orders of drivers who "
        "installed the application using your link.",
        disabled=False,
        service=Service.TAXI.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.TAXI, lang="en"
        ).title,
        slug="link_to_application_taxi_pro",
        how_to=CommonTileStates.HOW_TO_TAXI_EN.value,
        user_specific_param={},
        action=TileStatesAction(
            caption="Create link to the Yandex Pro",
            goal="create_link_to_application_taxi_pro",
            not_ready=False,
            short_caption="Yandex Pro link",
            params={},
        ),
    )
    LINK_TO_APP_PRO_RU = TileStatesStates(
        caption="Ссылка на приложение Яндекс Про",
        description="Размещайте ссылки на установку приложения. Получайте вознаграждение за первые заказы водителей, "
        "установивших приложение по вашей ссылке.",
        slug="link_to_application_taxi_pro",
        action=TileStatesAction(
            caption="Создать ссылку на Яндекс Про",
            goal="create_link_to_application_taxi_pro",
            not_ready=False,
            short_caption="Ссылка Яндекс Про",
            params={},
        ),
    )
    LINK_TO_APP_PRO_EN = TileStatesStates(
        caption="Link to the Yandex Pro app",
        description="Place links to install the application. Get rewarded for the first orders of drivers who "
        "installed the application using your link.",
        slug="link_to_application_taxi_pro",
        action=TileStatesAction(
            caption="Create link to the Yandex Pro",
            goal="create_link_to_application_taxi_pro",
            not_ready=False,
            short_caption="Yandex Pro link",
            params={},
        ),
    )


class GamesTileStates(Enum):
    BANNERS_WITH_SERVICE_DISABLED_RU = TileStatesStates(
        caption="Баннеры",
        description="Создайте свою партнерскую ссылку на игру или каталог игр и добавьте ее на сайт в виде баннера. "
        "Так вы сможете привлечь внимание к ссылке. Мы предоставим готовый дизайн или поможем правильно "
        "оформить ваш вариант. Вы получите вознаграждение за покупки пользователей, перешедших по ссылке.",
        disabled=True,
        hint="Инструмент монетизации будет доступен после заключения договора",
        how_to=CommonTileStates.HOW_TO_GAMES_RU.value,
        service=Service.GAMES.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.GAMES, lang="ru"
        ).title,
        slug="banners_games",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=True,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )
    BANNERS_WITH_SERVICE_DISABLED_EN = TileStatesStates(
        caption="Banners",
        description="Create your own affiliate link to a game or a catalog of games and add it to the site as a banner."
        " This way you can draw attention to the link. We will provide a ready-made design or help "
        "you design your version correctly. You will receive a reward for the purchases "
        "of users who clicked on the link.",
        disabled=True,
        hint="The monetization tool will be available after the conclusion of the contract",
        how_to=CommonTileStates.HOW_TO_GAMES_EN.value,
        service=Service.GAMES.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.GAMES, lang="en"
        ).title,
        slug="banners_games",
        user_specific_param={},
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=True,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )
    BANNERS_WITH_SERVICE_RU = TileStatesStates(
        caption="Баннеры",
        description="Создайте свою партнерскую ссылку на игру или каталог игр и добавьте ее на сайт в виде баннера. "
        "Так вы сможете привлечь внимание к ссылке. Мы предоставим готовый дизайн или поможем правильно "
        "оформить ваш вариант. Вы получите вознаграждение за покупки пользователей, перешедших по ссылке.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_GAMES_RU.value,
        service=Service.GAMES.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.GAMES, lang="ru"
        ).title,
        slug="banners_games",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )
    BANNERS_WITH_SERVICE_EN = TileStatesStates(
        caption="Banners",
        description="Create your own affiliate link to a game or a catalog of games and add it to the site as a banner."
        " This way you can draw attention to the link. We will provide a ready-made design or help you "
        "design your version correctly. "
        "You will receive a reward for the purchases of users who clicked on the link.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_GAMES_EN.value,
        service=Service.GAMES.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.GAMES, lang="en"
        ).title,
        slug="banners_games",
        user_specific_param={},
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )
    BANNERS_RU = TileStatesStates(
        caption="Баннеры",
        description="Создайте свою партнерскую ссылку на игру или каталог игр и добавьте ее на сайт в виде баннера. "
        "Так вы сможете привлечь внимание к ссылке. Мы предоставим готовый дизайн или поможем правильно "
        "оформить ваш вариант. Вы получите вознаграждение за покупки пользователей, перешедших по ссылке.",
        slug="banners_games",
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )
    BANNERS_EN = TileStatesStates(
        caption="Banners",
        description="Create your own affiliate link to a game or a catalog of games and add it to the site as a banner."
        " This way you can draw attention to the link. "
        "We will provide a ready-made design or help you design your version correctly. "
        "You will receive a reward for the purchases of users who clicked on the link.",
        slug="banners_games",
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/gDKvprMq5voQXg"),
        ),
    )


class CorpBrowserTileStates(Enum):
    PARTNER_LINKS_WITH_SERVICE_DISABLED_RU = TileStatesStates(
        caption="Партнерская ссылка",
        description="Скопируйте уникальную партнерскую ссылку, встройте ее в контент вашей страницы или отправьте "
        "представителю организации и получайте вознаграждение за установку Яндекс Браузера для "
        "организаций на компьютеры юридических лиц.",
        disabled=True,
        how_to=CommonTileStates.HOW_TO_GAMES_RU.value,
        service=Service.CORP_BROWSER.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CORP_BROWSER, lang="ru"
        ).title,
        slug="partner_links_corp_browser",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скопировать партнерскую ссылку",
            goal="copy",
            not_ready=True,
            short_caption="Партнерская ссылка",
            params=ReferralActionParams(
                status="pending",
                copy_title="Ваша партнерская ссылка",
                short_copy=True,
                templify_copy=True,
                status_message="Создаем вашу партнерскую ссылку...",
                copy_text_placeholder="Создаем вашу партнерскую ссылку...",
                copy_value="https://browser.yandex.ru/corp/builds?refid={clid}",
            ),
        ),
    )
    PARTNER_LINKS_WITH_SERVICE_DISABLED_EN = TileStatesStates(
        caption="Referral link",
        description="Copy a unique referral link, embed it in the content of your page or send it to a "
        "representative of the organization and get rewarded for installation of "
        "Yandex Browser for organizations on the computers of legal entities.",
        disabled=True,
        how_to=CommonTileStates.HOW_TO_GAMES_EN.value,
        service=Service.CORP_BROWSER.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CORP_BROWSER, lang="en"
        ).title,
        slug="partner_links_corp_browser",
        user_specific_param={},
        action=TileStatesAction(
            caption="Copy referral link",
            goal="copy",
            not_ready=True,
            short_caption="Referral link",
            params=ReferralActionParams(
                status="pending",
                copy_title="Your referral link",
                short_copy=True,
                templify_copy=True,
                status_message="Creating your referral link...",
                copy_text_placeholder="Creating your referral link...",
                copy_value="https://browser.yandex.ru/corp/builds?refid={clid}",
            ),
        ),
    )
    PLACE_MODERATED_RU = TileStatesStates(
        caption="Ваша площадка одобрена",
        description="Начните зарабатывать с Яндекс Браузером для организаций.\n\n<b>Если вы работаете онлайн</b>, "
        "опубликуйте партнёрскую ссылку на своей площадке. После этого вашим пользователям нужно:\n "
        "- Перейти по этой ссылке и зарегистрировать организацию.\n "
        "- Скачать Браузер и установить его на компьютеры.\n "
        "- Браузером должны пользоваться не менее 6 дней в течение двух недель с момента установки.\n\n"
        "<b>Если вы работаете офлайн:</b>\n - Самостоятельно перейдите по партнёрской ссылке и "
        "зарегистрируйте компанию, в которой планируете установить Браузер для организаций.\n "
        "- Скачайте Браузер по партнёрской ссылке и установите на компьютеры.\n "
        "- Браузером должны пользоваться не менее 6 дней в течение двух недель с момента установки.\n\n"
        "Партнёрская сеть Яндекс Браузера для организаций: "
        "{1}\nЕсли у вас есть вопросы, {2} — мы обязательно поможем.",
        disabled=False,
        slug="place_moderated_info_corp_browser",
        user_specific_param={},
    )
    PLACE_MODERATED_EN = TileStatesStates(
        caption="Your place is approved",
        description="Start making money with Yandex Browser for organizations.\n\n<b>If you work online</b>, "
        "publish a partner link on your site. After that, your users need to:\n "
        "- Follow this link and register an organization.\n "
        "- Download the Browser and install it on computers.\n "
        "- The browser must be used for at least 6 days within two weeks of installation.\n\n"
        "<b>If you work offline:</b>\n - Independently follow the partner link and register the company "
        "in which you plan to install the Browser for organizations.\n "
        "- Download the Browser using the partner link and install it on computers.\n "
        "- The browser must be used for at least 6 days within two weeks of installation.\n\n"
        "Partner Network of Yandex Browser for organizations: "
        "{1}\nIf you have any questions, please {2} — we will definitely help.",
        disabled=False,
        slug="place_moderated_info_corp_browser",
        user_specific_param={},
    )
    AUDI_ACTIONS_RU = TileStatesStates(
        caption="Какие дальнейшие действия ожидаем от вас:",
        description="Начните накапливать вознаграждения уже сейчас. Рассказываем, как это сделать.\n\n"
        "<b>Если вы работаете онлайн</b>, опубликуйте партнёрскую ссылку на своей площадке. "
        "После этого вашим пользователям нужно:\n "
        "- Перейти по этой ссылке и зарегистрировать организацию.\n "
        "- Скачать Браузер и установить его на компьютеры.\n "
        "- Браузером должны пользоваться не менее 6 дней в течение двух недель с момента установки."
        "\n\n<b>Если вы работаете офлайн:</b>\n "
        "- Самостоятельно перейдите по партнёрской ссылке и зарегистрируйте компанию, "
        "в которой планируете установить Браузер для организаций.\n "
        "- Скачайте Браузер по партнёрской ссылке и установите на компьютеры.\n "
        "- Браузером должны пользоваться не менее 6 дней в течение двух недель с момента установки.\n\n"
        "Партнёрская сеть Яндекс Браузера для организаций: "
        "{1}\nЕсли у вас есть вопросы, {2} — мы обязательно поможем.",
        disabled=False,
        slug="audi_actions_info_corp_browser",
        user_specific_param={},
    )
    AUDI_ACTIONS_EN = TileStatesStates(
        caption="What further actions do we expect from you:",
        description="Start accumulating rewards right now. We tell you how to do it.\n\n<b>If you work online</b>, "
        "publish a partner link on your site. After that, your users need to:\n "
        "- Follow this link and register an organization.\n "
        "- Download the Browser and install it on computers.\n "
        "- The browser must be used for at least 6 days within two weeks of installation.\n\n"
        "<b>If you work offline:</b>\n - Independently follow the partner link and register the company "
        "in which you plan to install the Browser for organizations.\n "
        "- Download the Browser using the partner link and install it on computers.\n "
        "- The browser must be used for at least 6 days within two weeks of installation.\n\n"
        "Partner Network of Yandex Browser for organizations: "
        "{1}\nIf you have any questions, please {2} — we will definitely help.",
        disabled=False,
        slug="audi_actions_info_corp_browser",
        user_specific_param={},
    )
    BANNERS_WITH_SERVICE_RU = TileStatesStates(
        caption="Баннеры",
        description="Скачайте готовые баннеры и разместите их на своём сайте или в блоге вместе с вашей реферальной "
        "ссылкой. Они помогут привлечь внимание аудитории и повысить количество установок.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_GAMES_RU.value,
        service=Service.CORP_BROWSER.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CORP_BROWSER, lang="ru"
        ).title,
        slug="banners_corp_browser",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/Zom4O4l9ZhkuWg"),
        ),
    )
    BANNERS_WITH_SERVICE_EN = TileStatesStates(
        caption="Banners",
        description="Download the ready-made banners and post them on your website or blog along with your referral"
        " link. They will help attract the attention of the audience and increase the number of installations.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_GAMES_EN.value,
        service=Service.CORP_BROWSER.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CORP_BROWSER, lang="en"
        ).title,
        slug="banners_corp_browser",
        user_specific_param={},
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/Zom4O4l9ZhkuWg"),
        ),
    )
    BANNERS_RU = TileStatesStates(
        caption="Баннеры",
        description="Скачайте готовые баннеры и разместите их на своём сайте или в блоге вместе с вашей реферальной "
        "ссылкой. Они помогут привлечь внимание аудитории и повысить количество установок.",
        slug="banners_corp_browser",
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(link="https://disk.yandex.ru/d/Zom4O4l9ZhkuWg"),
        ),
    )
    BANNERS_EN = TileStatesStates(
        caption="Banners",
        description="Download the ready-made banners and post them on your website or blog along with your referral"
        " link. They will help attract the attention of the audience and increase the number of installations.",
        slug="banners_corp_browser",
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(link="https://disk.yandex.ru/d/Zom4O4l9ZhkuWg"),
        ),
    )


class EdaTileStates(Enum):
    PARTNER_LINKS_WITH_SERVICE_RU = TileStatesStates(
        caption="Партнерская ссылка",
        description="Создайте и разместите ссылку на приложение. Получайте вознаграждение за первые заказы "
        "пользователей, которые установили приложение по вашей ссылке. Первые заказы в ресторанах "
        "и магазинах учитываются отдельно, поэтому выплату можно получить за каждый из них.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_EDA_RU.value,
        service=Service.EDA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.EDA, lang="ru"
        ).title,
        slug="partner_links_eda",
        user_specific_param={},
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_eda",
            not_ready=False,
            short_caption="Партнерская ссылка",
            params={},
        ),
    )
    PARTNER_LINKS_WITH_SERVICE_EN = TileStatesStates(
        caption="Partner link",
        description="Create and share a link to the app. Get rewarded for the first orders placed by users who "
        "installed the app using your link. First orders from restaurants and stores are counted "
        "separately, so you earn for both of them.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_EDA_EN.value,
        service=Service.EDA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.EDA, lang="en"
        ).title,
        slug="partner_links_eda",
        user_specific_param={},
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_eda",
            not_ready=False,
            short_caption="Partner link",
            params={},
        ),
    )
    PARTNER_LINKS_RU = TileStatesStates(
        caption="Партнерская ссылка",
        description="Создайте и разместите ссылку на приложение. Получайте вознаграждение за первые заказы "
        "пользователей, которые установили приложение по вашей ссылке. Первые заказы в ресторанах "
        "и магазинах учитываются отдельно, поэтому выплату можно получить за каждый из них.",
        slug="partner_links_eda",
        action=TileStatesAction(
            caption="Создать ссылку",
            goal="create_partner_links_eda",
            not_ready=False,
            short_caption="Партнерская ссылка",
            params={},
        ),
    )
    PARTNER_LINKS_EN = TileStatesStates(
        caption="Partner link",
        description="Create and share a link to the app. Get rewarded for the first orders placed by users who "
        "installed the app using your link. First orders from restaurants and stores are counted "
        "separately, so you earn for both of them.",
        slug="partner_links_eda",
        action=TileStatesAction(
            caption="Create link",
            goal="create_partner_links_eda",
            not_ready=False,
            short_caption="Partner link",
            params={},
        ),
    )
    BANNERS_WITH_SERVICE_RU = TileStatesStates(
        caption="Баннеры",
        description="Добавьте в контент сайта нашу партнерскую ссылку в виде баннера. "
        "Вы можете выбрать готовый дизайн или предложить менеджеру свой вариант креатива.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_EDA_RU.value,
        service=Service.EDA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.EDA, lang="ru"
        ).title,
        slug="banners_eda",
        user_specific_param={},
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(
                link="https://disk.yandex.ru/d/lNt0RWdPeeXo4w/Yandex%20Eda?adj_adgroup=%7BCLID%7D"
            ),
        ),
    )
    BANNERS_WITH_SERVICE_EN = TileStatesStates(
        caption="Banners",
        description="Add our partner link in the form of a banner to the site content. "
        "You can choose a ready-made design or offer your creative option to the manager.",
        disabled=False,
        how_to=CommonTileStates.HOW_TO_EDA_EN.value,
        service=Service.EDA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.EDA, lang="en"
        ).title,
        slug="banners_eda",
        user_specific_param={},
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(
                link="https://disk.yandex.ru/d/lNt0RWdPeeXo4w/Yandex%20Eda?adj_adgroup=%7BCLID%7D"
            ),
        ),
    )
    BANNERS_RU = TileStatesStates(
        caption="Баннеры",
        description="Добавьте в контент сайта нашу партнерскую ссылку в виде баннера. "
        "Вы можете выбрать готовый дизайн или предложить менеджеру свой вариант креатива.",
        slug="banners_eda",
        action=TileStatesAction(
            caption="Скачать баннеры",
            goal="href",
            not_ready=False,
            short_caption="Баннеры",
            params=LinkActionParams(
                link="https://disk.yandex.ru/d/lNt0RWdPeeXo4w/Yandex%20Eda?adj_adgroup=%7BCLID%7D"
            ),
        ),
    )
    BANNERS_EN = TileStatesStates(
        caption="Banners",
        description="Add our partner link in the form of a banner to the site content. "
        "You can choose a ready-made design or offer your creative option to the manager.",
        slug="banners_eda",
        action=TileStatesAction(
            caption="Download banners",
            goal="href",
            not_ready=False,
            short_caption="Banners",
            params=LinkActionParams(
                link="https://disk.yandex.ru/d/lNt0RWdPeeXo4w/Yandex%20Eda?adj_adgroup=%7BCLID%7D"
            ),
        ),
    )


class TileStatesCombination(Enum):
    MARKET_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.MARKET.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.MARKET, lang="ru"
                        ).title,
                    ),
                    actions=[
                        MarketTileStates.PARTNER_LINKS_MARKET_RU.value,
                        MarketTileStates.WIDGETS_MARKET_RU.value,
                        MarketTileStates.ARTICLE_NUMBER_MARKET_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    MARKET_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.MARKET.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.MARKET, lang="en"
                        ).title,
                    ),
                    actions=[
                        MarketTileStates.PARTNER_LINKS_MARKET_EN.value,
                        MarketTileStates.WIDGETS_MARKET_EN.value,
                        MarketTileStates.ARTICLE_NUMBER_MARKET_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    TRAVEL_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="ru"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_RU.value,
                        TravelTileStates.PARTNER_LINKS_RU.value,
                        TravelTileStates.WIDGETS_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    TRAVEL_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="en"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_EN.value,
                        TravelTileStates.PARTNER_LINKS_EN.value,
                        TravelTileStates.WIDGETS_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    TRAVEL_TOOLS_WITH_PARTNER_API_PROMOCODE_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="ru"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_RU.value,
                        TravelTileStates.PARTNER_API_WO_HINT_RU.value,
                        TravelTileStates.WIDGETS_RU.value,
                        TravelTileStates.PARTNER_LINKS_RU.value,
                        TravelTileStates.PROMOCODES_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    TRAVEL_TOOLS_WITH_PARTNER_API_PROMOCODE_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="en"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_EN.value,
                        TravelTileStates.PARTNER_API_WO_HINT_EN.value,
                        TravelTileStates.WIDGETS_EN.value,
                        TravelTileStates.PARTNER_LINKS_EN.value,
                        TravelTileStates.PROMOCODES_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    TRAVEL_TOOLS_WITH_PARTNER_API_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="ru"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_RU.value,
                        TravelTileStates.PARTNER_API_WO_HINT_RU.value,
                        TravelTileStates.PARTNER_LINKS_RU.value,
                        TravelTileStates.WIDGETS_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    TRAVEL_TOOLS_WITH_PARTNER_API_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TRAVEL.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TRAVEL, lang="en"
                        ).title,
                    ),
                    actions=[
                        TravelTileStates.BANNERS_EN.value,
                        TravelTileStates.PARTNER_API_WO_HINT_EN.value,
                        TravelTileStates.PARTNER_LINKS_EN.value,
                        TravelTileStates.WIDGETS_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    TAXI_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TAXI.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TAXI, lang="ru"
                        ).title,
                    ),
                    actions=[
                        TaxiTileStates.WIDGET_RU.value,
                        TaxiTileStates.LINK_TO_APP_PRO_RU.value,
                        TaxiTileStates.LINK_TO_APP_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    TAXI_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.TAXI.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.TAXI, lang="en"
                        ).title,
                    ),
                    actions=[
                        TaxiTileStates.WIDGET_EN.value,
                        TaxiTileStates.LINK_TO_APP_PRO_EN.value,
                        TaxiTileStates.LINK_TO_APP_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    GAMES_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.GAMES.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.GAMES, lang="ru"
                        ).title,
                    ),
                    actions=[
                        GamesTileStates.BANNERS_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    GAMES_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.GAMES.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.GAMES, lang="en"
                        ).title,
                    ),
                    actions=[
                        GamesTileStates.BANNERS_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    EDA_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.EDA.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.EDA, lang="ru"
                        ).title,
                    ),
                    actions=[
                        EdaTileStates.PARTNER_LINKS_RU.value,
                        EdaTileStates.BANNERS_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    EDA_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.EDA.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.EDA, lang="en"
                        ).title,
                    ),
                    actions=[
                        EdaTileStates.PARTNER_LINKS_EN.value,
                        EdaTileStates.BANNERS_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
    CORP_BROWSER_TOOLS_RU = TileStatesStates(
        caption="Инструменты монетизации",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.CORP_BROWSER.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.CORP_BROWSER, lang="ru"
                        ).title,
                    ),
                    actions=[
                        CorpBrowserTileStates.BANNERS_RU.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_RU.value,
    )
    CORP_BROWSER_TOOLS_EN = TileStatesStates(
        caption="Monetization tools",
        description="",
        disabled=False,
        slug="tools",
        user_specific_param=ToolsModel(
            tools=[
                Tools(
                    service=ServiceModel(
                        name=Service.CORP_BROWSER.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=Service.CORP_BROWSER, lang="en"
                        ).title,
                    ),
                    actions=[
                        CorpBrowserTileStates.BANNERS_EN.value,
                    ],
                )
            ]
        ),
        how_to=CommonTileStates.HOW_TO_EN.value,
    )
