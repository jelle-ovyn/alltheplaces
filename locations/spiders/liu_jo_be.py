from scrapy.spiders import SitemapSpider

from locations.categories import Categories, apply_category
from locations.structured_data_spider import StructuredDataSpider


class LiuJoBESpider(SitemapSpider, StructuredDataSpider):
    name = "liu_jo_be"
    item_attributes = {"brand": "Liu Jo", "brand_wikidata": "Q3835099"}
    sitemap_urls = ["https://stores.liujo.com/robots.txt"]
    sitemap_rules = [(r"/en/belgium/", "parse_sd")]

    def post_process_item(self, item, response, ld_data, **kwargs):
        item.pop("name")

        apply_category(Categories.SHOP_CLOTHES, item)

        yield item
