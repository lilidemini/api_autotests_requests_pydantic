from enum import Enum
from typing import Any

from common.onboarding.promo.models import (
    AdditionalParamsData,
    ButtonsData,
    PromoData,
    TextParams,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)


class RegistrationPromoInfo(Enum):
    TRIAL_INFO_RU = dict(
        id=1,
        title="{service}",
        text="",
        label="Выбрать программу",
        legal_text=None,
        trial_agreement_instrumental=None,
    )
    TRIAL_INFO_EN = dict(
        id=2,
        title="{service}",
        text="",
        label="Select program",
        legal_text=None,
        trial_agreement_instrumental=None,
    )
    NON_TRIAL_INFO_RU = dict(
        id=3,
        title="{service}",
        text="",
        label="Выбрать программу",
        legal_text=None,
        trial_agreement_instrumental=None,
    )
    NON_TRIAL_INFO_EN = dict(
        id=4,
        title="{service}",
        text="",
        label="Select program",
        legal_text=None,
        trial_agreement_instrumental=None,
    )


def get_registration_promo_info(
    temp_id: int, service: Service, lang: str | None = "ru"
) -> PromoData:
    data = (
        f"TRIAL_INFO_{lang.upper()}"
        if service.is_trial(service=service)
        else f"NON_TRIAL_INFO_{lang.upper()}"
    )
    return generate_registration_promo_info(
        **RegistrationPromoInfo[data].value
        | {"temp_id": temp_id, "service": service, "lang": lang}
    )


def generate_registration_promo_info(**kwargs: dict[str, Any]) -> PromoData:
    service, lang = kwargs.get("service", {}), kwargs.get("lang", {}).upper()
    service_title = ServiceTitle.get_service_title(service=service, lang=lang).title
    return PromoData(
        id=kwargs["temp_id"],
        title=kwargs["title"],
        text=kwargs["text"],
        additional_text=None,
        legal_text=kwargs["legal_text"],
        is_read=False,
        is_promo=True,
        view="default",
        place="under_header",
        content_type="common_notification",
        image=None,
        text_params=TextParams(
            service=service_title,
            services=service_title,
            trial_agreement_instrumental=kwargs["trial_agreement_instrumental"],
        ),
        buttons=[
            ButtonsData(
                index=0,
                label=kwargs.get("label", "Начать тестовый период"),
                link="",
                full_close=True,
                once_close=False,
                new_window=False,
            )
        ],
        options=AdditionalParamsData(
            locations=["onboarding"],
            service_id=kwargs.get("service", {}).value,
            service_name=kwargs.get("service", {}).name.lower(),
        ),
    )
