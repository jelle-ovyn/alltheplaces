from locations.categories import Categories, apply_category
from locations.storefinders.stockist import StockistSpider


class OilAndVinegarSpider(StockistSpider):
    name = "oil_and_vinegar"
    item_attributes = {"brand": "Oil & Vinegar", "brand_wikidata": "Q107987188"}
    key = "u23294"

    def parse_item(self, item, location):
        if any(f["name"] == "Gesloten vestingen" for f in location["filters"]):
            return
        item["branch"] = item.pop("name").removeprefix("Oil & Vinegar ")

        apply_category(Categories.SHOP_DELI, item)

        yield item
