from enum import Enum

from common.common.base_enums import FormType
from common.common.roles import Role
from common.common.utills import flat_list
from common.core.resource_availability.test_data import Resources


class ServiceAvailabilityStructure:
    role: Role
    resources: tuple[Resources, ...]
    form_type: FormType | None = None

    @classmethod
    def get_resources(cls):
        if cls.form_type:
            return [(cls.role, cls.form_type, resource) for resource in cls.resources]
        return [(cls.role, resource) for resource in cls.resources]


class AdminResources(ServiceAvailabilityStructure):
    role = Role.ADMIN
    resources = Resources.get_pb_base_admin_resources()


class ManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_CPA
    resources = Resources.get_pb_base_manager_resources()


class TrialPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_CPA_TRIAL
    resources = Resources.get_pb_base_offer_partner_resources()


class LegalEntityPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_CPA
    form_type = FormType.LEGAL_ENTITY
    resources = (
        *Resources.get_pb_base_offer_partner_resources(),
        Resources.FINANCE,
    )


class SelfEmployedPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_CPA
    form_type = FormType.SELF_EMPLOYED
    resources = (
        *Resources.get_pb_base_offer_partner_resources(),
        Resources.FINANCE,
        Resources.RECEIPTS,
    )


class ResourcesTestData(Enum):
    ADMIN = [AdminResources]
    MANAGER = [ManagerResources]
    TRIAL_OFFER_PARTNER = [TrialPartnerResources]
    OFFER_PARTNER = [LegalEntityPartnerResources, SelfEmployedPartnerResources]

    def get_resources(self):
        return flat_list([resource.get_resources() for resource in self.value])
