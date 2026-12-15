from locations.categories import Categories, apply_category
from locations.json_blob_spider import JSONBlobSpider


class SelexionSpider(JSONBlobSpider):
    name = "selexion"
    item_attributes = {"brand": "Selexion", "name": "Selexion"}
    start_urls = [
        "https://www.selexion.be/components/ajax/cart/get-service-points.php?strZipcode=&intRadius=&intCategoryNo=&strType=dealerlocator&lang=nl&intFilter="
    ]

    skip_auto_cc_domain = True

    def pre_process_data(self, feature):
        feature["ref"] = feature["addressno"]
        feature["lat"] = feature["latittude"]
        feature["street_address"] = " ".join([feature.pop("address"), feature["addressnumber"]])
        feature["website"] = "https://www.selexion.be" + feature["href"]

    def post_process_item(self, item, response, feature):
        item["operator"] = feature["companyname"]
        apply_category(Categories.SHOP_ELECTRONICS, item)
        yield item
