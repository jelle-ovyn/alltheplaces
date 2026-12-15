from locations.categories import Categories, apply_category
from locations.hours import OpeningHours
from locations.items import set_temporarily_closed
from locations.storefinders.storemapper import StoremapperSpider


class ApmMonacoSpider(StoremapperSpider):
    name = "apm_monaco"
    item_attributes = {"brand": "APM Monaco", "brand_wikidata": "Q85738954"}
    company_id = "12892"
    drop_attributes = {"website"}

    def parse_item(self, item, location):
        name = item.pop("name").replace("\xa0", " ")
        item["branch"] = name.removeprefix("1 ").removeprefix("APM ").removeprefix("Monaco ")
        item["addr_full"] = location["address"]

        # The reverse geocoder places central Rome in Vatican City
        if "Rome" in item["addr_full"]:
            item["country"] = "IT"

        if "temporarily closed" in location["custom_field_1"].lower():
            set_temporarily_closed(item)
        else:
            item["opening_hours"] = OpeningHours()
            for field in ("custom_field_1", "custom_field_2", "custom_field_3"):
                item["opening_hours"].add_ranges_from_string(location[field].replace("24 Hours", "0:00AM - 11:59PM"))

        apply_category(Categories.SHOP_JEWELRY, item)

        yield item
