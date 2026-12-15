from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class VeroModaBESpider(JSONBlobSpider):
    name = "vero_moda_be"
    item_attributes = {"brand": "Vero Moda", "brand_wikidata": "Q640418"}
    start_urls = ["https://www.veromoda.com/api/stores/en-be?city=&type=json&redirect=false"]
    name_is_branch = True

    def pre_process_data(self, feature):
        feature["ref"] = feature.pop("physicalId")
        feature.update(feature.pop("address"))
        feature.pop("countryCode")
        feature["street_address"] = feature.pop("street")

    def post_process_item(self, item, response, feature):
        item["branch"] = item["branch"].removeprefix("Vero Moda ")

        apply_category(Categories.SHOP_CLOTHES, item)

        yield item
