from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import regions, rules, locations, items, web_world
from . import options as GauntletDarkLegacyOptions


class GauntletDarkLegacyWorld(World):
    """
    Guantlet Dark Legacy is a dungeon crawler with the goal to defeat the evil Skorn
    """
    game = "Gauntlet Dark Legacy"
    web = web_world.GauntletDarkLegacy()

    options_dataclass = GauntletDarkLegacyOptions.GauntletDarkLegacyOptions
    options: GauntletDarkLegacyOptions.GauntletDarkLegacyOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Overworld"

    def create_regions(self):
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self):
        rules.set_all_rules(self)

    def create_items(self):
        items.create_all_items(self)

    def create_item(self, name: str) -> items.GauntletDarkLegacyItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> dict:

        valid_locations = locations.get_valid_locations(self)
        return {
            "valid_locations": list(valid_locations.values()),
            "start_with_max_keys": self.options.start_with_max_keys.value,
            "level_unlock_items": self.options.level_unlock_items.value,
            "realm_unlock_items": self.options.realm_unlock_items.value,
            "shard_item_randomization": self.options.shard_randomization.value,
            "gargoyle_key_randomization": self.options.gargoyle_key_randomization.value,
            "chest_randomization": self.options.chest_randomization.value,
            "barrel_randomization": self.options.barrel_randomization.value,
            "legend_randomization": self.options.legend_randomization.value,
        }


