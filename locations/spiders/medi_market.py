from scrapy.spiders import SitemapSpider

from locations.categories import Categories, apply_category
from locations.structured_data_spider import StructuredDataSpider


class MediMarketSpider(SitemapSpider, StructuredDataSpider):
    name = "medi_market"
    item_attributes = {"brand": "Medi-Market", "brand_wikidata": "Q124218548"}
    sitemap_urls = ["https://stores.medi-market.be/sitemap-stores-nl.xml"]
    sitemap_rules = [(r"/nl/.", "parse_sd")]

    def post_process_item(self, item, response, ld_data, **kwargs):
        item["ref"] = item["ref"].rsplit("/", 1)[1]
        if item["ref"].startswith(("apotheek", "pharmacie")):
            apply_category(Categories.PHARMACY, item)
        elif item["ref"].startswith("instituts"):
            apply_category(Categories.SHOP_BEAUTY, item)
        else:
            apply_category(Categories.SHOP_CHEMIST, item)

        yield item
