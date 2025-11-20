from data.services_config_data import ServiceNames

REDIRECTIONS_DATA_TAG_500 = {
    ServiceNames.YANDEX: {
        'ru': 'prinimaiut_iany_500',
        'en': 'accepts_yans_500',
        'ar': 'tqbl_lyns_500',
    },
    ServiceNames.PLAYHOP: {
        'en': 'accepts_hops_500',
        'ar': 'yqbl_lqfzt_500',
    },
    ServiceNames.ALLWEBGAMES: {'en': 'accepts_coins_500', 'ar': 'yuqbl_ldf_b_ml_lkwynz_500'},
    ServiceNames.WOWSPIELE: {
        'de': 'akzeptiert_muenzen_500',
    },
    ServiceNames.JUEGOCASA: {
        'es': 'acepta_monedas_500',
    },
    ServiceNames.YANGO: {'en': 'accepts_coins_500'},
}

REDIRECT_DATA_DIFF_TAGS = {
    'education_693': {
        ServiceNames.YANDEX: 'educational',
    },
    'mobile_171': {
        ServiceNames.YANDEX: 'mobilnye_334',
        ServiceNames.PLAYHOP: 'mobile_334',
        ServiceNames.ALLWEBGAMES: 'mobile_334',
        ServiceNames.WOWSPIELE: 'mobile_334',
        ServiceNames.JUEGOCASA: 'movil_334',
        ServiceNames.YANGO: 'mobile_334',
    },
    'ar': {
        'mobile_171': {
            ServiceNames.YANDEX: 'mwbyl_334',
            ServiceNames.PLAYHOP: 'mwbyl_334',
            ServiceNames.ALLWEBGAMES: 'mwbyl_334',
            ServiceNames.WOWSPIELE: 'mobile_334',
            ServiceNames.JUEGOCASA: 'movil_334',
            ServiceNames.YANGO: 'mwbyl_334',
        },
    },
}
