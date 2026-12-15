import json

from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class PrikEnTikBESpider(JSONBlobSpider):
    name = "prik_en_tik_be"
    item_attributes = {"brand": "Prik & Tik", "name": "Prik & Tik"}
    start_urls = ["https://www.prikentik.be/winkels"]

    def extract_json(self, response):
        script = response.xpath('//script[contains(text(), "let config")]/text()').get()
        return json.JSONDecoder().raw_decode(script[script.index('"stores":') + 9 :])[0]

    def pre_process_data(self, feature):
        feature.pop("name")
        feature["street_address"] = f'{feature.pop("street")} {feature.pop("street_number")}'
        feature["city"] = feature.pop("municipal")

    def post_process_item(self, item, response, feature):
        apply_category(Categories.SHOP_ALCOHOL, item)
        yield item
