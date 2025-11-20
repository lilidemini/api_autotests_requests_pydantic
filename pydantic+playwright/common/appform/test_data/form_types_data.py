from enum import (
    Enum,
    unique,
)

from common.appform.models import FormTypes
from common.common.base_enums import FormType
from common.services.test_data import Service
from config import conf


@unique
class FormTypesData(Enum):
    INDIVIDUAL_RU = dict(
        id="individual",
        label="Физическое лицо",
        description="Вы не самозанятый, не индивидуальный предприниматель и не представитель компании.",
    )
    INDIVIDUAL_EN = dict(
        id="individual",
        label="Individual",
        description="You are not self-employed, an individual entrepreneur or a company representative.",
    )
    SELF_EMPLOYED_RU = dict(
        id="self_employed",
        label="Самозанятый или физическое лицо",
        description="Вы можете работать как самозанятый с {services} уже сейчас. "
        "С остальными сервисами — как физическое лицо.",
    )
    SELF_EMPLOYED_EN = dict(
        id="self_employed",
        label="Self-employed or individual",
        description="You can work as a self-employed person with {services} now. "
        "With other services — as an individual.",
    )
    LEGAL_ENTITY_RU = dict(
        id="legal_entity",
        label="Юридическое лицо или индивидуальный предприниматель",
        description="",
    )
    LEGAL_ENTITY_EN = dict(
        id="legal_entity",
        label="Legal entity or Individual entrepreneur",
        description="",
    )

    @classmethod
    def get_pb_data(cls):
        FormTypesData.SELF_EMPLOYED_RU.value.update(
            dict(label="Самозанятый", description="")
        )
        return [FormTypesData.SELF_EMPLOYED_RU, FormTypesData.LEGAL_ENTITY_RU]

    @classmethod
    def get_data(
        cls, lang: str, services_str: str, form_types: list[FormType]
    ) -> list[FormTypes, ...]:
        have_self_employed = FormType.SELF_EMPLOYED in form_types
        return [
            FormTypes(
                id=form_type.value.get("id"),
                label=form_type.value.get("label"),
                description=form_type.value.get("description").format(
                    services=services_str
                ),
            )
            for form_type in (cls.get_pb_data() if conf.is_pb else cls)
            if form_type.name.endswith(lang.upper())
            and (
                not form_type.name.startswith(FormType.SELF_EMPLOYED.name)
                or have_self_employed
            )
        ]


def get_all_conditions(service: Service):
    conditions = (
        (FormType.INDIVIDUAL, False),
        (FormType.SELF_EMPLOYED, True),
        (FormType.LEGAL_ENTITY, True),
        (FormType.LEGAL_ENTITY, False),
    )
    if Service.without_resident_individuals(service=service):
        return conditions
    return *conditions, (FormType.INDIVIDUAL, True)
