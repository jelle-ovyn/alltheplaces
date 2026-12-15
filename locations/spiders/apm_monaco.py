from locations.categories import Categories, apply_category
from locations.hours import OpeningHours
from locations.storefinders.storemapper import StoremapperSpider


class ApmMonacoSpider(StoremapperSpider):
    name = "apm_monaco"
    item_attributes = {"brand": "APM Monaco", "brand_wikidata": "Q85738954"}
    company_id = "12892"
    skip_auto_cc_domain = True

    def parse_item(self, item, location):
        item["branch"] = item.pop("name").removeprefix("APM ")
        item["addr_full"] = location["address"]
        item["opening_hours"] = OpeningHours()
        item["opening_hours"].add_ranges_from_string(location["custom_field_1"])

        apply_category(Categories.SHOP_JEWELRY, item)

        yield item
