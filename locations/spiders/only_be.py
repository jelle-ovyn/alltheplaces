from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class OnlyBESpider(JSONBlobSpider):
    name = "only_be"
    item_attributes = {"brand": "ONLY", "brand_wikidata": "Q12329792"}
    start_urls = ["https://www.only.com/api/stores/en-be?city=&type=json&redirect=false"]
    name_is_branch = True

    def pre_process_data(self, feature):
        feature["ref"] = feature.pop("physicalId")
        feature.update(feature.pop("address"))
        feature.pop("countryCode")
        feature["street_address"] = feature.pop("street")

    def post_process_item(self, item, response, feature):
        apply_category(Categories.SHOP_CLOTHES, item)

        yield item
