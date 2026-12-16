from scrapy import Spider

from locations.categories import Categories, apply_category
from locations.items import Feature


class ParisLondresBESpider(Spider):
    name = "paris_londres_be"
    item_attributes = {"brand": "Paris Londres", "name": "Paris Londres"}
    start_urls = ["https://www.parislondres.be/nl/winkels"]

    def parse(self, response):
        for shop in response.xpath('//a[contains(@class, "overview-item")]'):
            item = Feature()
            item["website"] = shop.xpath("@href").get()
            item["ref"] = item["website"].split("/")[-2]
            item["lat"] = shop.xpath("@data-latitude").get()
            item["lon"] = shop.xpath("@data-longitude").get()
            item["branch"] = shop.xpath("@data-title").get()
            item["addr_full"] = shop.xpath("string(.//address)").get()
            apply_category(Categories.SHOP_SHOES, item)
            yield item
