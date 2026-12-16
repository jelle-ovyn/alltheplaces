from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class Sport2000BESpider(JSONBlobSpider):
    name = "sport_2000_be"
    item_attributes = {"brand": "Sport 2000", "brand_wikidata": "Q262394"}
    start_urls = ["https://cdn.commoninja.com/api/v1/embed/00442ce9-95cd-4295-bd31-a64278f8856b"]
    locations_key = ["data", "widgetData", "pluginData", "data", "content", "items"]

    def pre_process_data(self, feature):
        feature["name"] = feature.pop("locationName")
        feature.pop("website")

    def post_process_item(self, item, response, feature):
        if not item["name"].startswith("SPORT 2000 "):
            return
        item["branch"] = item.pop("name").removeprefix("SPORT 2000 ")
        apply_category(Categories.SHOP_SPORTS, item)
        yield item
