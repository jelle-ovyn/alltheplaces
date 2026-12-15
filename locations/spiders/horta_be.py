import json

from scrapy import Spider

from locations.categories import Categories, apply_category
from locations.items import Feature


class HortaBESpider(Spider):
    name = "horta_be"
    item_attributes = {"brand": "Horta", "name": "Horta"}
    start_urls = ["https://horta.org/stores"]

    def parse(self, response):
        for card in response.xpath('//div[@class="meteor-store-locator-results__listing-card"]'):
            store = json.loads(card.xpath("@data-store").get())
            item = Feature()
            item["ref"] = store["id"]
            item["lat"] = store["coords"]["lat"]
            item["lon"] = store["coords"]["lng"]
            item["branch"] = (
                card.xpath("normalize-space(.//h3)").get().removeprefix("Horta Dier ").removeprefix("Horta ")
            )
            item["operator"] = card.xpath("normalize-space(.//h4)").get()
            item["addr_full"] = card.xpath("normalize-space(.//address)").get()
            item["phone"] = card.xpath('.//a[contains(@class, "phone-link")]/@href').get()
            item["website"] = card.xpath('.//a[contains(@class, "name-link")]/@href').get()
            if card.xpath('.//span[@class="component-tag-title"]/text()').get().strip() == "Dier":
                apply_category(Categories.SHOP_PET, item)
            else:
                apply_category(Categories.SHOP_GARDEN_CENTRE, item)
            yield item
