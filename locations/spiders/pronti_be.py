from locations.categories import Categories, apply_category
from locations.storefinders.storepoint import StorepointSpider


class ProntiBESpider(StorepointSpider):
    name = "pronti_be"
    item_attributes = {"brand": "Pronti", "name": "Pronti"}
    key = "163b3f7815eb89"
    drop_attributes = {"website"}

    def parse_item(self, item, location):
        item["branch"] = item.pop("name")

        apply_category(Categories.SHOP_SHOES, item)

        yield item
