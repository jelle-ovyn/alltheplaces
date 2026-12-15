import json

from scrapy import Selector

from locations.categories import Categories, apply_category
from locations.hours import DAYS_NL, OpeningHours
from locations.json_blob_spider import JSONBlobSpider


class WibraSpider(JSONBlobSpider):
    name = "wibra"
    item_attributes = {"brand": "Wibra", "brand_wikidata": "Q943405"}
    start_urls = ["https://www.wibra.be/nl/zoek-winkel/"]
    name_is_branch = True
    skip_auto_cc_domain = True

    def extract_json(self, response):
        return json.JSONDecoder().raw_decode(response.text, response.text.index("var shops = ") + 12)[0]

    def post_process_item(self, item, response, feature):
        info = Selector(text=feature["infoWindow"])
        address = [t.strip() for t in info.xpath("//address//text()").getall() if t.strip()]
        item["branch"] = item["branch"].removeprefix("Wibra ")
        if not address or item["branch"].startswith("Centraal Magazijn"):
            return
        item["addr_full"] = ", ".join(address)
        item["opening_hours"] = OpeningHours()
        item["opening_hours"].add_ranges_from_string(
            " ".join(info.xpath('//div[@class="openingstijden"]//span/text()').getall()), days=DAYS_NL
        )

        apply_category(Categories.SHOP_CLOTHES, item)

        yield item
