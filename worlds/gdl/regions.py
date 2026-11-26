from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region
from rule_builder.rules import OptionFilter, Has, True_

from .locations import LocationData

import json
from pathlib import Path

from .options import GargoyleKeyRandomization, RealmUnlockItems

if TYPE_CHECKING:
    from .world import GauntletDarkLegacyWorld

region_realm_data = {}

def create_and_connect_regions(world: GauntletDarkLegacyWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: GauntletDarkLegacyWorld) -> None:
    world.multiworld.regions.append(Region("Overworld", world.player, world.multiworld))
    location_list = get_regions_list()

    for realm in location_list:
        if world.options.randomized_realms[realm] != 1:
            continue
        print("creating region " + realm)
        world.multiworld.regions.append(Region(realm, world.player, world.multiworld))
        for level in location_list[realm]:
            if level == "None":
                continue
            else:
                print("creating level: " + realm + ' - ' + level)
                world.multiworld.regions.append(Region(realm + ' - ' + level, world.player, world.multiworld))

def realm_rule(world: GauntletDarkLegacyWorld, realm: str):
    gargoyle_filter = OptionFilter(GargoyleKeyRandomization, 0)
    realm_filter = OptionFilter(RealmUnlockItems, 0)
    rule1 = Has("Serpent Gargoyle Key", 12) | gargoyle_filter
    rule2 = Has("Eagle Gargoyle Key", 20) | gargoyle_filter
    rule3 = Has("Lion Gargoyle Key", 28) | gargoyle_filter
    rule4 = Has(realm + " Realm Unlock") | realm_filter

    if realm in ["Castle","Sky","Forest"]:
        return rule1 | rule4
    if realm in ["Dessert","Ice","Dream"]:
        return rule2 | rule4
    if realm in ["Battlefield"]:
        return rule3 | rule4
    return rule4

def connect_regions(world: GauntletDarkLegacyWorld) -> None:
    overworld = world.get_region("Overworld")
    location_list = get_regions_list()

    for realm in location_list:
        if world.options.randomized_realms[realm] != 1:
            continue
        print("connecting region " + realm)
        print(realm_rule(world, realm))
        overworld.connect(world.get_region(realm), "Oeverworld to " + realm, realm_rule(world, realm))
        region = world.get_region(realm)
        for level in location_list[realm]:
            level_name = realm + ' - ' + level
            if level == "None":
                continue
            else:
                if world.options.level_unlock_items:
                    region.connect(world.get_region(level_name), realm + " to " + level_name, Has(realm + " - " + level + " Unlock"))
                else:
                    region.connect(world.get_region(level_name), realm + " to " + level_name)

def get_regions_list() -> dict[str,list[LocationData]]:
    file_path = Path(__file__).parent / "data" / "archipelago_locations.json"
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    location_list = [LocationData(**loc) for loc in data["locations"]]

    levels_by_realm = {}
    for location in location_list:
        levels_by_realm.setdefault(location.realm, [])

        if location.level not in levels_by_realm[location.realm]:
            levels_by_realm[location.realm].append(location.level)

    return levels_by_realm

