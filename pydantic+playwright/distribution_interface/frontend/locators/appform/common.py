from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.modules.appform.first_step import AppformFirstStepModule
from distribution_interface.frontend.modules.appform.legal_entity_step import AppfromLegalEntityStep
from distribution_interface.frontend.modules.appform.payment_details_step import AppfromPaymentDetailsStep
from distribution_interface.frontend.modules.appform.personal_step import AppformPersonalStep
from distribution_interface.frontend.modules.appform.self_employed_step import AppformSelfEmployedStep
from distribution_interface.frontend.modules.appform.signer_step import AppformSignerStep
from distribution_interface.frontend.modules.appform.snils_step import AppformSnilsStep
from distribution_interface.frontend.modules.appform.submit_step import AppformSubmitStep


class AppformElements:
    def __init__(self, page: BasePage, lang: str, *, is_resident: bool):
        self.first_step = AppformFirstStepModule(selector='[class="p-appform__container"]', parent=page, lang=lang)
        self.personal_step = AppformPersonalStep(selector='[class="p-appform__container"]', parent=page, lang=lang)
        self.snils_step = AppformSnilsStep(selector='[class="p-appform__container"]', parent=page, lang=lang)
        self.payment_details = AppfromPaymentDetailsStep(
            selector='[class="p-appform__container"]', parent=page, lang=lang
        )
        self.legal_entity = AppfromLegalEntityStep(selector='[class="p-appform__container"]', parent=page, lang=lang)
        self.signer = AppformSignerStep(
            selector='[class="p-appform__container"]', parent=page, lang=lang, is_resident=is_resident
        )
        self.self_employed = AppformSelfEmployedStep(selector='[class="p-appform__container"]', parent=page, lang=lang)
        self.submit = AppformSubmitStep(
            selector='[class="p-appform__container"]', parent=page, lang=lang, is_resident=is_resident
        )
        self.back_button = BaseElement(selector='//span[text()="Назад" or text()="Back"]', parent=page)
