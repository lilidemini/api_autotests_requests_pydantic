# ID предметов в игре 1212! (96458)
from data.services_config_data import ServiceNames

PURCHASE_ID_IN_1212 = '3x3antiblock'

# ID предметов в игре кофе (279178)
PURCHASE_DIAMOND_IN_COFFEE = 'diamond'
PURCHASE_DIAMONDS_IN_COFFEE = 'diamonds'
PURCHASE_DIAMOND_1000_IN_COFFEE = 'diamond1000'
PURCHASE_DIAMOND_500_IN_COFFEE = 'diamond500'
PURCHASE_DIAMOND_10000_IN_COFFEE = 'diamond10000'

# ID предметов в игре Ежики
PURCHASE_35_GOLD_IN_HEDGIES = '1'

# ID не существующей покупки (для всех игр)
NON_EXISTING_PURCHASE_ID = 'noads1'

NOT_ENOUGH_MESSAGE_TEXT = {
    ServiceNames.YANDEX: {
        'ru': 'Не хватает {total} янов для покупки',
        'en': 'There is not enough {total} yans to buy',
    },
    ServiceNames.PLAYHOP: {
        'en': 'There is not enough {total} hops to buy',
    },
}
