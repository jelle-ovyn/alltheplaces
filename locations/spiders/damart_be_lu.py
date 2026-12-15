from scrapy.spiders import SitemapSpider

from locations.structured_data_spider import StructuredDataSpider


class DamartBeLuSpider(SitemapSpider, StructuredDataSpider):
    name = "damart_be_lu"
    item_attributes = {"brand": "Damart", "brand_wikidata": "Q3012602"}
    sitemap_urls = ["https://magasin.damart.be/locationsitemap1.xml"]

    def post_process_item(self, item, response, ld_data, **kwargs):
        item.pop("image", None)
        yield item
