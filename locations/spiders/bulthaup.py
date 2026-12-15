from locations.categories import Categories, apply_category
from locations.storefinders.wp_store_locator import WPStoreLocatorSpider


class BulthaupSpider(WPStoreLocatorSpider):
    name = "bulthaup"
    item_attributes = {"brand": "bulthaup", "brand_wikidata": "Q1004697"}
    allowed_domains = ["bulthaup.com"]
    iseadgg_countries_list = ["BE"]
    search_radius = 48
    max_results = 50

    def post_process_item(self, item, response, feature):
        item["branch"] = item.pop("name").removeprefix("bulthaup ")

        apply_category(Categories.SHOP_KITCHEN, item)

        yield item
