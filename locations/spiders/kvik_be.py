import json

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours, sanitise_day
from locations.json_blob_spider import JSONBlobSpider


class KvikBESpider(JSONBlobSpider):
    name = "kvik_be"
    item_attributes = {"brand": "Kvik", "brand_wikidata": "Q12323219"}
    start_urls = ["https://www.kvik.be/nl-be/vind-een-winkel"]
    name_is_branch = True

    def extract_json(self, response):
        return json.loads(response.xpath('//script[@id="__NEXT_DATA__"]/text()').get())["props"]["pageProps"]["stores"]

    def pre_process_data(self, feature):
        feature["address"]["street_address"] = feature["address"].pop("streetName")
        feature["lat"] = feature["address"]["latitude"]
        feature["lon"] = feature["address"]["longitude"]
        feature["phone"] = feature["contactInformation"]["phoneNumber"]
        feature["email"] = feature["contactInformation"]["email"]

    def post_process_item(self, item, response, feature):
        item["branch"] = item["branch"].removeprefix("Kvik ")
        item["website"] = f'https://www.kvik.be{feature["storePageUrl"]}'
        item["opening_hours"] = OpeningHours()
        for rule in feature["openingHours"]:
            day = sanitise_day(rule["dayName"], DAYS_NL)
            if rule["isOpen"]:
                item["opening_hours"].add_range(day, rule["startTime"], rule["endTime"], time_format="%H:%M:%S")
            else:
                item["opening_hours"].set_closed(day)

        apply_category(Categories.SHOP_KITCHEN, item)

        yield item
