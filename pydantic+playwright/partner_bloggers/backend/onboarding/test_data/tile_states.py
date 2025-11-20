from enum import Enum

from common.core.clids.helpers import get_user_clids_and_pages
from common.onboarding.common.models import (
    LinkActionParams,
    ReferralActionParams,
    TileStatesAction,
    TileStatesStates,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)

REFERRAL_ACTION_PARAMS = ReferralActionParams(
    status="pending",
    copy_title="Ваша реферальная ссылка",
    short_copy=True,
    templify_copy=True,
    status_message="Создаем вашу реферальную ссылку...",
    copy_text_placeholder="Создаем вашу реферальную ссылку...",
    copy_value="https://partner-bloggers.yandex.ru/v2/create/partner/cpa?clid={clid}",
)


class TileStatesActions(Enum):
    SET_PAYMENT = TileStatesAction(
        caption="Понятно, спасибо", goal="set_payment", not_ready=False, params={}
    )
    CREATE_ADS_CONTENT = TileStatesAction(
        caption="Создать пост",
        goal="create_ads_content",
        not_ready=False,
        params=LinkActionParams(link="/v2/tools/cpa/gen"),
    )
    FILLING_ANKETA = TileStatesAction(
        caption="Заполнить анкету", goal="filling_anketa", not_ready=False, params={}
    )
    COPY_REF_LINK = TileStatesAction(
        caption="Копировать ссылку",
        goal="copy",
        not_ready=True,
        short_caption="Реферальная ссылка",
        params=REFERRAL_ACTION_PARAMS,
    )
    ADD_NEW_PLACE = TileStatesAction(
        caption="Подать новую площадку",
        goal="href",
        not_ready=False,
        params=LinkActionParams(link="/v2/places/?add_place"),
    )


class CPATileStates(Enum):
    ACT_CONCLUDED = TileStatesStates(
        caption="Сформировали акт — ваша первая выплата скоро будет отправлена",
        description="Отслеживайте вознаграждение в разделе {2}. \n\n{1}",
        disabled=False,
        slug="act_concluded_cpa",
        user_specific_param={},
        action=TileStatesActions.SET_PAYMENT.value,
    )
    AUDI_ACTION = TileStatesStates(
        caption="Сводка",
        description="",
        disabled=False,
        slug="audi_actions",
        user_specific_param={},
    )
    CONFIRMING_CHECK = TileStatesStates(
        caption="Подтверждение прав доступа на",
        description="",
        disabled=False,
        slug="confirming_check",
        user_specific_param={},
    )
    DOCS_CHECKING = TileStatesStates(
        caption="Документы на проверке",
        description="Проверим в течение 2-14 рабочих дней.",
        disabled=False,
        slug="docs_checking",
        user_specific_param={},
    )
    EMPTY_ADS_CONTENT = TileStatesStates(
        caption="Нет рекламных ссылок",
        description="",
        slug="empty_ads_content",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        user_specific_param={},
        action=TileStatesActions.CREATE_ADS_CONTENT.value,
    )
    FILLING_ANKETA_TRIAL = TileStatesStates(
        caption="Площадка одобрена - заполните анкету",
        description="Нам нужно еще немного информации: на кого оформить договор и куда переводить вознаграждение. "
        "\n\nВы можете работать в тестовом режиме, но не затягивайте. Если не заключить договор, "
        "всё заработанное вознаграждение сгорит через месяц после регистрации.",
        disabled=False,
        slug="filling_anketa_trial_rsya",
        user_specific_param={},
        action=TileStatesActions.FILLING_ANKETA.value,
    )
    MONTH_STAT = TileStatesStates(
        caption="Доход за 30 дней",
        description="",
        slug="cpa_month_stats",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        user_specific_param={},
    )
    PLACE_ON_MODERATION = TileStatesStates(
        caption="Площадка отправлена на модерацию",
        description="Мы свяжемся с вами после того, как площадка пройдет модерацию.\n"
        "Модерация длится до 24 часов",
        slug="cpa_beta_moderation",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        user_specific_param={},
    )
    POST_HISTORY = TileStatesStates(
        caption="История постов",
        description="",
        slug="post_history",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        user_specific_param={},
    )
    REFERRAL_PROGRAM = TileStatesStates(
        caption="Реферальная программа",
        description="Выплаты: 500 руб за первый промодерированный пост при условии заключения договора рефералом"
        "\n15% от вознаграждения реферала в следующие 90 дней со дня регистрации при условии "
        "заключения договора",
        hint="Инструмент монетизации будет доступен после заключения договора",
        disabled=True,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        slug="cpa_ref_link",
        user_specific_param={},
        action=TileStatesActions.COPY_REF_LINK.value,
    )
    REFERRAL_PROGRAM_WITH_CONTRACT = TileStatesStates(
        caption="Реферальная программа",
        description="Выплаты: 500 руб за первый промодерированный пост при условии заключения договора рефералом"
        "\n15% от вознаграждения реферала в следующие 90 дней со дня регистрации при условии "
        "заключения договора",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        slug="cpa_ref_link",
        user_specific_param={},
    )
    USEFUL_LINKS = TileStatesStates(
        caption="Полезные ссылки",
        description="",
        disabled=False,
        service=Service.CPA.name.lower(),
        service_title=ServiceTitle.get_service_title(
            service=Service.CPA, lang="ru"
        ).title,
        slug="cpa_useful_links",
        user_specific_param={},
    )
    NO_MODERATED_PLACE = TileStatesStates(
        caption="Ни одна площадка не прошла модерацию",
        description="",
        disabled=False,
        slug="no_moderated_places",
        user_specific_param={},
        action=TileStatesActions.ADD_NEW_PLACE.value,
    )

    @classmethod
    def get_referral_program_with_link(cls, place_id: int) -> TileStatesStates:
        clid, = get_user_clids_and_pages(place_id=place_id, service=Service.CPA)
        params = REFERRAL_ACTION_PARAMS.dict()
        params.update(dict(copy_value=params.get("copy_value").format(clid=clid.clid)))
        action = TileStatesActions.COPY_REF_LINK.value.dict()
        action.update(dict(not_ready=False, params=params))
        return TileStatesStates(
            **cls.REFERRAL_PROGRAM_WITH_CONTRACT.value.dict(exclude={"action"}),
            action=TileStatesAction(**action),
        )
