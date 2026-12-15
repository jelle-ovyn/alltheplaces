from scrapy.spiders import SitemapSpider

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, sanitise_day
from locations.structured_data_spider import StructuredDataSpider


class BeterBedBESpider(SitemapSpider, StructuredDataSpider):
    name = "beter_bed_be"
    item_attributes = {"brand": "Beter Bed", "brand_wikidata": "Q831076"}
    sitemap_urls = ["https://www.beterbed.be/sitemap.xml"]
    sitemap_rules = [(r"/Winkels/belgie/", "parse_sd")]
    name_is_branch = True

    def pre_process_data(self, ld_data, **kwargs):
        for rule in ld_data["openingHoursSpecification"]:
            rule["dayOfWeek"] = sanitise_day(rule["dayOfWeek"], DAYS_NL)

    def post_process_item(self, item, response, ld_data, **kwargs):
        apply_category(Categories.SHOP_BED, item)

        yield item
