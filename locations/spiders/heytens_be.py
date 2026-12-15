import json

from scrapy import Selector

from locations.categories import Categories, apply_category
from locations.items import Feature
from locations.json_blob_spider import JSONBlobSpider


class HeytensBESpider(JSONBlobSpider):
    name = "heytens_be"
    item_attributes = {"brand": "Heytens", "brand_wikidata": "Q90565231"}
    start_urls = ["https://www.heytens.com/be-fr/showrooms"]

    def extract_json(self, response):
        return json.loads(response.xpath('//*[contains(@data-live-props-value, "markers")]/@data-live-props-value').get())[
            "map"
        ]["markers"]

    def parse_feature_array(self, response, feature_array):
        for marker in feature_array:
            popup = Selector(text=marker["infoWindow"]["content"])
            address = popup.xpath('//p[@class="mb-2"]/text()').getall()
            item = Feature()
            item["ref"] = popup.xpath("//a/@href").get().rsplit("/", 1)[1]
            item["website"] = response.urljoin(popup.xpath("//a/@href").get())
            item["branch"] = marker["title"].removeprefix("Heytens ")
            item["lat"] = marker["position"]["lat"]
            item["lon"] = marker["position"]["lng"]
            item["addr_full"] = f'{address[0].strip()}, {" ".join(" ".join(address[1:]).split())}'

            apply_category(Categories.SHOP_CURTAIN, item)

            yield item
