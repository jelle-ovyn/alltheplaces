from scrapy.spiders import SitemapSpider

from locations.categories import Categories, apply_category
from locations.structured_data_spider import StructuredDataSpider


class BangOlufsenSpider(SitemapSpider, StructuredDataSpider):
    name = "bang_olufsen"
    item_attributes = {"brand": "Bang & Olufsen", "brand_wikidata": "Q790020"}
    sitemap_urls = ["https://stores.bang-olufsen.com/robots.txt"]
    sitemap_rules = [(r"/en/[^/]+/[^/]+/[^/]+$", "parse_sd")]

    def post_process_item(self, item, response, ld_data, **kwargs):
        item.pop("image")
        item.pop("name")
        apply_category(Categories.SHOP_HIFI, item)
        yield item
