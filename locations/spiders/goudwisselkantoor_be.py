import json

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours, sanitise_day
from locations.json_blob_spider import JSONBlobSpider


class GoudwisselkantoorBESpider(JSONBlobSpider):
    name = "goudwisselkantoor_be"
    item_attributes = {"brand": "Goudwisselkantoor", "brand_wikidata": "Q123943113"}
    start_urls = ["https://www.goudwisselkantoor.be/"]
    name_is_branch = True

    def extract_json(self, response):
        return json.JSONDecoder().raw_decode(response.text, response.text.index("LocationFinder(") + 15)[0]

    def pre_process_data(self, feature):
        feature["name"] = feature.pop("post_title")
        feature["street_address"] = feature.pop("address")
        feature["website"] = feature.pop("guid")

    def post_process_item(self, item, response, feature):
        if feature["country"] != "BE" or feature["disabled"]:
            return
        item["opening_hours"] = OpeningHours()
        for rule in feature["opening_hours"].values():
            if rule["changed"]:
                continue
            day = sanitise_day(rule["day_long"], DAYS_NL)
            if rule["whole_day_closed"]:
                item["opening_hours"].set_closed(day)
            else:
                item["opening_hours"].add_range(day, rule["from"], rule["to"], time_format="%H:%M:%S")

        apply_category(Categories.SHOP_GOLD_BUYER, item)

        yield item
