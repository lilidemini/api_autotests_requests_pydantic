from data.locations import USA_WASHINGTON_FAKEGEO

SKIP_GUARD = {'skip-guard': 1}
NO_ADV_PARAMS = {
    'gptAdvMock': '{"emptyTimes":100,"responseTimeMs":100}',
    'contextAdvMock': '{"emptyTimes":100,"renderTimeMs":100}',
}
NO_INTERNATIONAL_ADV = {'gptAdvMock': '{"emptyTimes":100,"responseTimeMs":100}'}
USA_FAKEGEO = {'fakegeo': USA_WASHINGTON_FAKEGEO}
DEBUG_MODE = {'debug-mode': 1}

NO_INSTREAM_FLAG = {'fullscreen_google_instream_ads': False}
SKIP_SPLASH_SCREEN_WAIT_FLAG = {'splash_screen_time_limit': 1}
