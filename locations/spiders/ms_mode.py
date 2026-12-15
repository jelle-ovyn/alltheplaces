from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours
from locations.json_blob_spider import JSONBlobSpider


class MsModeSpider(JSONBlobSpider):
    name = "ms_mode"
    item_attributes = {"brand": "MS Mode", "brand_wikidata": "Q6718117"}
    start_urls = [
        "https://www.msmode.be/on/demandware.store/Sites-MSMode-Site/nl_BE/Stores-FindStores?showMap=true&radius=300&lat=51&long=4"
    ]
    locations_key = "stores"
    name_is_branch = True

    def pre_process_data(self, feature):
        feature["street_address"] = feature.pop("address1")

    def post_process_item(self, item, response, feature):
        if "storeHours" in feature:
            item["opening_hours"] = OpeningHours()
            item["opening_hours"].add_ranges_from_string(feature["storeHours"].replace("<br>", ";"), days=DAYS_NL)
        apply_category(Categories.SHOP_CLOTHES, item)
        yield item
