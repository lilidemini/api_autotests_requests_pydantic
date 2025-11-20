# Googlebot используем в тестах для всех языков
# Yandexbot используем в тестах только для КУБР (ru, kk, uk, be)
# Semrushbot в тестах не используем (за исключением критичных кейсов, если потребуется)

BOTS_USER_AGENT = {
    'YANDEXBOT': {"userAgent": 'Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)'},
    'GOOGLEBOT': {
        "userAgent": 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +http://www.google.com/bot.html) Chrome/112.0.0.0 Safari/537.36'
    },
    'SEMRUSH': {'userAgent': 'SemrushBot'},
}

GOOGLEBOT_USER_AGENT_MOBILE = {
    "userAgent": 'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'
}
