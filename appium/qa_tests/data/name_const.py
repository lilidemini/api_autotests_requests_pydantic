from enum import StrEnum


class TestNameSettings(StrEnum):
    ENG_BROWSER = '_eng_browser'
    RU_ONLY = '_ru_only_'
    USA_ONLY = '_usa_only_'
    EU_ONLY = '_eu_only_'
    GDPR = '_gdpr_'
    HEADLESS = '_hscreenshot_'
    DISABLE_JS = '_disable_js'
    CUSTOM_EXP = '_custom_exp_'
