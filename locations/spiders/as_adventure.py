import json

from locations.categories import Categories, apply_category
from locations.hours import OpeningHours, sanitise_day
from locations.json_blob_spider import JSONBlobSpider


class AsAdventureSpider(JSONBlobSpider):
    name = "as_adventure"
    item_attributes = {"brand": "A.S.Adventure", "brand_wikidata": "Q1815008"}
    start_urls = ["https://www.asadventure.com/nl/winkels.html"]
    name_is_branch = True

    def extract_json(self, response):
        data = response.xpath('//script[@data-hono-key="AEMScenes_StoreLocator"]/text()').get()
        return json.loads(data.strip().removeprefix("<!--").removesuffix("-->"))["props"]["storeInformation"]

    def pre_process_data(self, feature):
        feature["ref"] = feature.pop("code")
        feature["name"] = feature.pop("storeName")
        feature["phone"] = feature.pop("phoneNumber")
        feature["address"]["street_address"] = " ".join(
            filter(None, [feature["address"].pop("street"), feature["address"].pop("number")])
        )
        feature["lat"] = feature["geographic"]["latitude"]
        feature["lon"] = feature["geographic"]["longitude"]

    def post_process_item(self, item, response, feature):
        item["website"] = f'https://www.asadventure.com/nl/{feature["relativeStorePagePath"]}.html'
        item["opening_hours"] = OpeningHours()
        for rule in feature["scheduleEntries"]:
            if rule["isExceptional"]:
                continue
            if rule["closed"]:
                item["opening_hours"].set_closed(sanitise_day(rule["day"]))
            else:
                item["opening_hours"].add_range(sanitise_day(rule["day"]), rule["openingHour"], rule["closingHour"])

        apply_category(Categories.SHOP_OUTDOOR, item)

        yield item
