from scrapy.spiders import SitemapSpider

from locations.categories import Categories, apply_category
from locations.structured_data_spider import StructuredDataSpider


class EggoBESpider(SitemapSpider, StructuredDataSpider):
    name = "eggo_be"
    item_attributes = {"brand": "èggo", "brand_wikidata": "Q137668296"}
    sitemap_urls = ["https://www.eggo.be/showrooms-sitemap.xml"]
    sitemap_rules = [(r"/nl/onze-showrooms/.+/", "parse_sd")]
    name_is_branch = True

    def post_process_item(self, item, response, ld_data, **kwargs):
        item["branch"] = item["branch"].removeprefix("èggo ")
        apply_category(Categories.SHOP_KITCHEN, item)
        yield item
