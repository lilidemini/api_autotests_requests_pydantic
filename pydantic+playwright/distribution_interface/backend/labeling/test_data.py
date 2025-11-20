from enum import Enum


class BaseCreative(Enum):
    def __init__(self, *dct):
        self.result = dct[0]
        self.country = self.result.get("country")
        self.inn = self.result.get("inn")
        self.subject_type = self.result.get("subject_type")
        self.legal_form = self.result.get("legal_form")
        self.vat_rate = self.result.get("vat_rate")
        self.description = self.result.get("description")
        self.form = self.result.get("form")
        self.media_data = self.result.get("media_data")
        self.product = self.result.get("product")
        self.first_name = self.result.get("first_name")
        self.last_name = self.result.get("last_name")
        self.patronym = self.result.get("patronym")
        self.text_data = self.result.get("text_data")


PROMO_PRODUCT = dict(
    type="promocode",
    promocode="test-promocode",
)
LINK_PRODUCT = dict(
    type="link",
    full_url="https://abracadabra.com",
)
WIDGET_PRODUCT = dict(
    type="widget",
    widget_container='<div id="marketWidget"></div>',
    widget_code='<!-- Yandex.Market Widget -->\n<script async src="https://aflt.market.yandex.ru/widget/script/api" '
    'type="text/javascript"></script>\n<script type="text/javascript">\n    (function (w) '
    '{\n        function start() {\n            w.removeEventListener("YaMarketAffiliateLoad", start);\n '
    '           w.YaMarketAffiliate.createWidget({type:"offers",\n\tcontainerId:"marketWidget",\n\t'
    'params:{clid:2331511,\n\t\tsearchText:"шарф женский",\n\t\tthemeId:1 } });\n        }\n       '
    ' w.YaMarketAffiliate\n            ? start()\n            : w.addEventListener("YaMarketAffiliateLoad'
    '", start);\n    })(window);\n</script>\n<!-- End Yandex.Market Widget -->\n',
)


class CreativeTasks(BaseCreative):
    PROMOCODE_TEXT_IP = dict(
        country="225",
        inn="712200985989",
        subject_type="legal",
        legal_form=4,
        vat_rate=4,
        description="test description",
        form="text-block",
        media_data=[],
        product=PROMO_PRODUCT,
        text_data=["test textdata"],
    )
    WIDGET_TEXT_GRAPH_OOO = dict(
        country="225",
        inn="7704640507",
        subject_type="legal",
        legal_form=1,
        vat_rate=3,
        description="test description",
        form="text-graphic-block",
        media_data=[
            dict(
                media_url="https://ord-temp-files.s3.yandex.net/testing/902e0f185ceada56b3f9b6646cbc30958e9b23a5c1393f64e480f8b9e8f22c7d",
                media_url_file_type="image",
            )
        ],
        product=WIDGET_PRODUCT,
        text_data=["test textdata"],
    )
    LINK_BANNER_PHYS = dict(
        country="225",
        inn="526317984689",
        subject_type="phys",
        vat_rate=3,
        first_name="Тест",
        last_name="Тестовый",
        patronym="Тестович",
        description="test description",
        form="banner",
        media_data=[
            dict(
                media_url="https://ord-temp-files.s3.yandex.net/testing/902e0f185ceada56b3f9b6646cbc30958e9b23a5c1393f64e480f8b9e8f22c7d",
                media_url_file_type="image",
            )
        ],
        product=LINK_PRODUCT,
        text_data=[],
    )
    TASK_FOR_UPDATE = dict(
        description="test description",
        form="text-block",
        media_data=[],
        text_data=["test textdata"],
    )
