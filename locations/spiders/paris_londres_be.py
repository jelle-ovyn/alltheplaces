from scrapy import Spider

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours, sanitise_day
from locations.items import Feature


class ParisLondresBESpider(Spider):
    name = "paris_londres_be"
    item_attributes = {"brand": "Paris Londres", "brand_wikidata": "Q142878746", "name": "Paris Londres"}
    start_urls = ["https://www.parislondres.be/nl/winkels"]

    def parse(self, response):
        for shop in response.xpath('//a[contains(@class, "overview-item")]'):
            item = Feature()
            item["website"] = shop.xpath("@href").get()
            item["ref"] = item["website"].split("/")[-2]
            item["lat"] = shop.xpath("@data-latitude").get()
            item["lon"] = shop.xpath("@data-longitude").get()
            item["city"] = shop.xpath("@data-title").get()
            item["addr_full"] = shop.xpath("string(.//address)").get()
            apply_category(Categories.SHOP_SHOES, item)
            yield response.follow(item["website"], self.parse_shop, cb_kwargs={"item": item})

    def parse_shop(self, response, item):
        item["phone"] = response.xpath('//*[@id="shop-intro"]//a[starts-with(@href, "tel:")]/@href').get()
        item["facebook"] = response.xpath('//*[@id="social-list"]//a[contains(@href, "facebook.com")]/@href').get()
        item["opening_hours"] = OpeningHours()
        for row in response.xpath('//*[@id="shop-hours"]//div[contains(@class, "day ")]'):
            day, hours = row.xpath("./span/text()").getall()
            if hours == "Gesloten":
                item["opening_hours"].set_closed(sanitise_day(day, DAYS_NL))
            else:
                item["opening_hours"].add_range(sanitise_day(day, DAYS_NL), *hours.split(" - "))
        yield item
