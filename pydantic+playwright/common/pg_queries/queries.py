from enum import Enum
from pathlib import Path


class BaseQuery(Enum):
    __ALIAS__: str = ""

    def get_query(self, **kwargs) -> str:
        return _read_query_from_file(Path(self.__ALIAS__) / self.value, **kwargs)


class UserSelectionQueries(BaseQuery):
    __ALIAS__ = "users"
    PARTNER_BY_ROLE = "get_partner_by_role.sql"
    MANAGER_BY_ROLE = "get_manager_by_role.sql"
    USER_BY_ROLE = "get_user_by_role.sql"
    USER_BY_ROLE_AND_SERVICE = "get_user_by_role_and_service.sql"
    USER_BY_ID = "get_user_by_id.sql"
    USER_BY_PLACE_STATUS = "get_user_by_place_status_for_external.sql"
    USER_ID = "get_user_id.sql"
    USER_ROLE = "get_user_role.sql"
    USER_BY_SERVICE = "get_user_by_added_service.sql"
    USER_BY_FORM_TYPE = "get_user_by_specific_form_type.sql"
    USER_WITH_ACTIVE_CONTRACTS = "get_user_with_active_contracts.sql"
    USER_WITH_CONTRACT = "get_user_with_contract.sql"
    USER_WITH_CONTRACT_AND_PROMO = "get_user_with_contract_for_check_promo.sql"
    USER_WITH_TERMINATED_CONTRACT = "get_user_with_terminated_contract.sql"
    USER_WITH_TERMINATED_CONTRACT_AND_PROMO = (
        "get_user_with_terminated_contract_for_check_promo.sql"
    )
    USER_WITH_EXACT_NUMBER_OF_CONTRACTS = "get_user_with_exact_number_of_contracts.sql"
    INVITED_USER_WITH_EXACT_NUMBER_OF_CONTRACTS = (
        "get_invited_user_with_exact_number_of_contracts.sql"
    )
    USER_WITH_CREATIVES = "get_user_with_creatives.sql"
    USER_WITH_TRIAL_PROGRAM = "get_user_with_trial_program.sql"
    USER_WITH_REJECTED_PLACE = "get_user_with_rejected_place.sql"
    USER_WITH_NOT_PAYED_ACTS = "get_user_with_contract_and_not_payed_acts.sql"
    USER_PROGRAMS = "get_user_programs.sql"
    USER_MODERATED_PROGRAMS = "get_user_moderated_programs.sql"
    USER_CONNECTED_PROGRAMS = "get_user_connected_programs.sql"
    USER_BY_STATISTICS_TABLE = "get_user_by_statistics_table.sql"
    USER_SIGNUP_FORM = "get_user_signup_form.sql"
    USER_STATUS = "get_user_status.sql"
    USER_WITH_ONLY_PB_CONTRACTS = "get_user_with_only_pb_contract.sql"
    USER_BY_ROLE_AND_FORM_TYPE = "get_user_by_role_and_form_type.sql"
    USER_CURRENCY = "get_user_currency.sql"
    USER_WITH_POST = "get_user_with_post.sql"
    USER_WITHOUT_POST = "get_user_without_post.sql"
    USER_WITHOUT_REJECTED_POST = "get_user_without_rejected_posts.sql"
    USER_WITH_REJECTED_POST = "get_user_with_rejected_post.sql"
    ACTIVE_DI_USERS = "get_active_di_users.sql"
    APPLICATION = "get_application.sql"

    # only partner bloggers users
    PB_USER_WITH_NOT_MODERATED_PLACE = "get_pb_user_with_not_moderated_place.sql"
    PB_USER_WITH_APPROVED_PLACE = "get_pb_user_with_approved_place.sql"
    PB_USER_WITH_CLID = "get_pb_user_with_clid.sql"
    PB_USER_WITH_PLACE_BY_TIMELINE = "get_pb_user_with_place_by_timeline.sql"


class IntakeQueries(BaseQuery):
    __ALIAS__ = "intake"
    TRACEBACK = "get_traceback.sql"
    DATA_FROM_CH = "get_data_from_ch.sql"
    COUNT_STATISTICS = "count_statistics.sql"


class AssessorQueries(BaseQuery):
    __ALIAS__ = "assessor"
    USER_ID = "get_user_id.sql"
    ROLE_ID = "get_role_id.sql"
    TICKET_ID = "get_ticket_id.sql"
    TICKET_ID_BY_USER = "get_ticket_id_by_user.sql"
    DOCUMENT_TICKET = "get_document_ticket.sql"
    REVIEW_RESULT = "get_review_result.sql"
    INSERT_RIGHTS_MROLEUSER = "insert_rights_mroleuser.sql"
    NEW_MODERATION = "get_new_assessor_moderation.sql"
    INSERT_NEW_MODERATION = "insert_new_assessor_moderation.sql"
    TICKET_ID_BY_PLACE_ID = "get_ticket_id_by_place_id.sql"
    TURN_ON_FEATURE_FLAG = "turn_on_feature_flag.sql"


class ClidsQueries(BaseQuery):
    __ALIAS__ = "clids"
    CLID = "get_clid.sql"
    USER_CLIDS = "get_user_clids.sql"
    USER_CLIDS_BY_SERVICE = "get_user_clids_by_service.sql"
    USER_CLID_TYPES = "get_user_clid_types.sql"
    AUTOGEN_INFO = "get_autogen_info.sql"
    USER_AUTOGEN_INFO = "get_user_autogen_info.sql"
    USER_PAGES_ID_BY_SERVICE = "get_user_pages_id_by_service.sql"
    CLIDS_AND_PAGES_BY_PLACE_ID = "get_clids_and_pages_by_place_id.sql"
    USER_SETS = "get_user_sets.sql"
    USER_PACKS = "get_user_packs.sql"


class CommonQueries(BaseQuery):
    __ALIAS__ = "common"
    SERVICE_ID = "get_service_id.sql"
    PROGRAM_NAME = "get_program_name.sql"
    ALL_PROGRAMS = "get_all_programs.sql"
    COUNTRIES = "get_countries.sql"
    CONTRACT_COUNTRIES_ID = "get_contract_countries_id.sql"
    VALUES_FROM_TABLE = "get_values_from_table.sql"
    SUCCEEDED_SESSION = "get_succeeded_by_user_and_service.sql"
    MODERATION_STATUS = "get_moderation_status_caption.sql"
    SERVICE_INFO = "get_service_info.sql"
    UPDATE_NOTIFICATIONS = "update_distribution_notifications.sql"
    THRESHOLD = "get_threshold.sql"
    UTM_TAGS = "get_utm_tags.sql"
    INVALIDATE_CACHE = "invalidate_cache.sql"
    GET_INVALIDATE_CACHE = "get_invalidate_cache.sql"
    SERVICE_ID_BY_PROGRAM_NAME = "get_id_by_program_name.sql"
    INN_MOCK = "insert_into_inn_test_mock.sql"
    INN_VALID_RULE = "insert_into_inn_valid_rule.sql"


class PlacesQueries(BaseQuery):
    __ALIAS__ = "places"
    PLACE_ID_BY_OWNER = "get_place_id_by_owner.sql"
    USER_ACTIVE_PLACES = "get_user_active_places.sql"
    PLACE_OWNER = "get_place_owner.sql"
    OWNERSHIP_PARTNER_URL = "get_ownership_partner_url.sql"
    PLACE_LINK_BY_TYPE_PLACE = "get_place_link_by_type_place.sql"
    PLACE_BY_LINK = "get_place_by_link.sql"
    USER_PB_PLACES_NAME = "get_user_pb_places_name.sql"
    UPDATE_OWNERSHIP_PARTNER_URL = "update_ownership_partner_url.sql"
    STATUSES = "get_place_statuses.sql"
    UNIQUE_VISITORS = "get_place_unique_visitors.sql"
    REGISTRATION_FLAG = "get_place_registration_flag_by_id.sql"


class StatisticsQueries(BaseQuery):
    __ALIAS__ = "statistics"
    TABLE_COLUMNS = "get_table_columns.sql"
    TABLES_BY_CONTAINER = "get_tables_by_container.sql"
    USERS_ENABLED_TABS = "get_users_enabled_tabs.sql"


class ContractsQueries(BaseQuery):
    __ALIAS__ = "contracts"
    CONTRACTS_INFO = "get_user_contracts_info.sql"
    CONTRACT_INFO = "get_contract_info.sql"
    USER_CONTRACT_IDS = "get_user_contract_ids.sql"
    USER_ACTIVE_CONTRACT_IDS = "get_user_active_contract_ids.sql"
    BANK_INFO = "get_bank_info.sql"
    NON_RESIDENT_CONTRACT_INFO = "get_nonresident_contracts_info.sql"
    CURRENCY_INFO = "get_currency_info.sql"
    INVITED_CONTRACT_INFO = "get_invited_user_contract_info.sql"
    USER_REVOKE_ALLOWED_STATUS = "get_user_revoke_allowed_status.sql"
    CONTRACT_FORM_OFFERS = "get_contract_form_offers.sql"
    CONTRACT_DATES = "get_contract_dates.sql"


class AppformQueries(BaseQuery):
    __ALIAS__ = "appform"
    USER_WITH_EMPTY_APP_FORM = "get_user_by_empty_app_form.sql"
    USER_BY_APP_FORM_STATE = "get_user_by_appform_state.sql"
    LEGAL_USER_BY_APP_FORM_STATE = "get_legal_user_by_appform_state.sql"
    RESIDENT_LEGAL_BLOCK = "get_resident_legal_block.sql"
    PAYMENT_DETAILS = "get_payment_details.sql"
    DELETE_SIGN_UP_BLOCK_BY_INN = "delete_sign_up_block_by_inn.sql"
    UPDATE_SIGN_UP_INN = "update_sign_up_inn.sql"
    UPDATE_ESIA_DATA = "update_esia_data.sql"


class PromoQueries(BaseQuery):
    __ALIAS__ = "promo"
    GET_NOTIFICATION = "get_notification.sql"
    DELETE_NOTIFICATION = "delete_notification.sql"


class CreativesQueries(BaseQuery):
    __ALIAS__ = "creatives"
    GET_DATA = "get_data.sql"


class AdminQueries(BaseQuery):
    __ALIAS__ = "admin"
    USER_NOTIFICATIONS = "get_user_notifications.sql"
    NOTIFICATION_TYPES = "get_notification_types.sql"
    USER_EMAILS = "get_user_emails.sql"


class ActsQueries(BaseQuery):
    __ALIAS__ = "acts"
    LAST_PAYMENT_DATE = "get_last_act_payment_date.sql"


class PostsQueries(BaseQuery):
    __ALIAS__ = "posts"
    GET_POST_LINK = "get_post_link_by_type_place.sql"
    UPDATE_CREATION_DATE_OF_POST_LINK = "update_creation_date_of_post_link.sql"
    UPDATE_SHORT_LINK = "update_short_link.sql"


class RegistrationQueries(BaseQuery):
    __ALIAS__ = "registration"
    GET_REFERRER_CLID = "get_referrer_clid.sql"
    REFERRAL_REGISTRATION_FRAUD = "get_referral_registration_fraud.sql"
    UPDATE_REFERRAL_REGISTRATION_FRAUD = "update_referral_registration_fraud.sql"


def _read_query_from_file(path: str, **kwargs) -> str:
    with Path(Path(__file__).parent / path).open() as file:
        return file.read().format(**kwargs)
