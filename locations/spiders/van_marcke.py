from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule

from locations.categories import Categories, apply_category
from locations.structured_data_spider import StructuredDataSpider


class VanMarckeSpider(CrawlSpider, StructuredDataSpider):
    name = "van_marcke"
    item_attributes = {"brand": "Van Marcke"}
    start_urls = ["https://www.vanmarcke.com/nl/vind-een-winkel"]
    rules = [Rule(LinkExtractor(allow=r"/nl/vind-een-winkel/.", deny=r"technics"), "parse_sd")]
    skip_auto_cc_domain = True

    def post_process_item(self, item, response, ld_data, **kwargs):
        item.pop("name")
        apply_category(Categories.SHOP_BATHROOM_FURNISHING, item)
        yield item
