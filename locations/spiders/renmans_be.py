import json

from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class RenmansBESpider(JSONBlobSpider):
    name = "renmans_be"
    item_attributes = {"brand": "Renmans", "brand_wikidata": "Q63184410"}
    start_urls = ["https://www.renmans.be/fr/boucheries"]
    name_is_branch = True

    def extract_json(self, response):
        return json.loads(response.xpath('//script[@data-drupal-selector="drupal-settings-json"]/text()').get())[
            "stores"
        ]["stores"]

    def pre_process_data(self, feature):
        feature["ref"] = feature["link"].rsplit("/", 1)[1]
        feature["website"] = feature.pop("link")
        feature["street_address"] = feature.pop("address")

    def post_process_item(self, item, response, feature):
        apply_category(Categories.SHOP_BUTCHER, item)

        yield item
