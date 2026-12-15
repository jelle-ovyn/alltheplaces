import json

from scrapy import Spider

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours, sanitise_day
from locations.items import Feature


class DilleKamilleSpider(Spider):
    name = "dille_kamille"
    item_attributes = {"brand": "Dille & Kamille", "brand_wikidata": "Q65154379"}
    start_urls = ["https://www.dille-kamille.be/nl/winkels/"]
    skip_auto_cc_domain = True

    def parse(self, response):
        for store in response.xpath('//li[contains(@class, "storelocator__stores__item")]'):
            marker = json.loads(store.xpath("@data-marker").get())
            item = Feature()
            item["ref"] = store.xpath("@id").get()
            item["lat"] = marker["latitude"]
            item["lon"] = marker["longitude"]
            item["branch"] = store.xpath(".//h5//text()").get()
            item["addr_full"] = store.xpath('.//*[contains(@class, "address")]//text()').get()
            item["website"] = store.xpath(".//a/@href").get()
            item["opening_hours"] = OpeningHours()
            for rule in json.loads(store.xpath(".//a/@data-times").get())[:7]:
                day = sanitise_day(rule["day"], DAYS_NL)
                if rule["is_open"]:
                    item["opening_hours"].add_range(day, rule["opening_time"], rule["closing_time"])
                else:
                    item["opening_hours"].set_closed(day)

            apply_category(Categories.SHOP_HOUSEWARE, item)

            yield item
