import json

from locations.categories import Categories, apply_category
from locations.hours import DAYS, OpeningHours
from locations.json_blob_spider import JSONBlobSpider


class SwissSenseSpider(JSONBlobSpider):
    name = "swiss_sense"
    item_attributes = {"brand": "Swiss Sense", "brand_wikidata": "Q110908101"}
    start_urls = ["https://www.swisssense.be/beddenwinkel"]
    name_is_branch = True
    skip_auto_cc_domain = True

    def extract_json(self, response):
        data = json.loads(response.xpath('//script[@id="__NEXT_DATA__"]/text()').get())
        for query in data["props"]["pageProps"]["dehydratedState"]["queries"]:
            if "allLocationdata" in query["state"]["data"].get("entry", {}):
                return query["state"]["data"]["entry"]["allLocationdata"]

    def pre_process_data(self, feature):
        feature["ref"] = feature["url"]
        feature["street_address"] = feature["address"]["streetWithNumber"]
        feature["lat"] = feature["_geoloc"]["lat"]
        feature["lon"] = feature["_geoloc"]["lng"]

    def post_process_item(self, item, response, feature):
        item["branch"] = item["branch"].removeprefix("Swiss Sense ")
        item["website"] = feature["website"].split("?")[0]
        item["opening_hours"] = OpeningHours()
        for rule in feature["openingHours"]:
            for slot in ("1", "2"):
                if rule.get(f"from{slot}"):
                    item["opening_hours"].add_range(
                        DAYS[rule["dayOfWeek"] - 1], rule[f"from{slot}"], rule[f"to{slot}"]
                    )

        apply_category(Categories.SHOP_BED, item)

        yield item
