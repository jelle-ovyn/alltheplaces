from locations.categories import Categories, apply_category
from locations.storefinders.stockist import StockistSpider


class OneillSpider(StockistSpider):
    name = "oneill"
    item_attributes = {"brand": "O'Neill", "brand_wikidata": "Q2043372"}
    key = "u7064"

    def parse_item(self, item, location):
        if location["filters"][0]["name"] == "Repair Center":
            return
        item.pop("name")

        apply_category(Categories.SHOP_CLOTHES, item)

        yield item
