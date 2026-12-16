import json

from locations.categories import Categories, apply_category
from locations.hours import DAYS, OpeningHours
from locations.json_blob_spider import JSONBlobSpider


class RiverWoodsSpider(JSONBlobSpider):
    name = "river_woods"
    item_attributes = {"brand": "River Woods", "name": "River Woods"}
    start_urls = ["https://www.riverwoods.net/nl_be/stores"]
    name_is_branch = True

    def extract_json(self, response):
        script = response.xpath('//script[contains(text(), "markers")]/text()').get()
        return json.JSONDecoder().raw_decode(script[script.index('"markers":') + 10 :])[0]

    def pre_process_data(self, feature):
        feature["ref"] = feature["id"]
        feature["street_address"] = feature.pop("street")[0]
        feature["phone"] = feature["contact_phone"]
        feature["email"] = feature["contact_mail"]
        feature.pop("address")

    def post_process_item(self, item, response, feature):
        item["opening_hours"] = OpeningHours()
        for index, ranges in enumerate(feature["schedule"]["openingHours"]):
            if ranges:
                for rule in ranges:
                    item["opening_hours"].add_range(DAYS[index - 1], rule["start_time"], rule["end_time"])
            else:
                item["opening_hours"].set_closed(DAYS[index - 1])
        apply_category(Categories.SHOP_CLOTHES, item)
        yield item
