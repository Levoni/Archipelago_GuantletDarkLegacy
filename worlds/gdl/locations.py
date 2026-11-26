from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

import json
from pathlib import Path


class LocationData:
    name: str
    id: int
    realm: str
    level: str
    minPlayers: int
    type: int
    def __init__(self, name: str, id: int, realm: str, level: str, minPlayers: int, type: int):
        self.name = name
        self.id = id
        self.realm = realm
        self.level = level
        self.minPlayers = minPlayers
        self.type = type

if TYPE_CHECKING:
    from .world import GauntletDarkLegacyWorld

def get_location_list() -> list[LocationData]:
    file_path = Path(__file__).parent / "data" / "archipelago_locations.json"
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return [LocationData(**loc) for loc in data["locations"]]

def get_location_name_to_ids() -> dict[str, int]:
    location_list = get_location_list()
    location_dict = {}
    for l in location_list:
        location_dict[l.name] = l.id
    return location_dict

def get_valid_locations(world: GauntletDarkLegacyWorld) -> dict[str, int]:
    location_dict = {}
    for _ in get_location_list():
        if (world.options.randomized_realms[_.realm] != 1
                or _.minPlayers > world.options.min_player_level_load):
            continue

        if _.type == 1 and not world.options.chest_randomization: # Chest Locations
            continue
        if _.type == 2 and not world.options.barrel_randomization: # Barrel Locations
            continue
        # if _.type == 3: # Runestone Locations
        #     continue
        if _.type == 4 and not world.options.legend_randomization: # Legend Items
            continue
        if _.type == 5 and not world.options.level_unlock_items: # Level Unlock
            continue
        if _.type == 6 and not world.options.realm_unlock_items: # Realm Unlock
            continue
        if _.type == 7 and not world.options.gargoyle_key_randomization:  # Realm Unlock
            continue
        if _.type == 8 and not world.options.shard_randomization:  # Realm Unlock
            continue

        location_dict[_.name] = _.id
    return location_dict


# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.
LOCATION_NAME_TO_ID = get_location_name_to_ids()

class GauntletDarkLegacyLocation(Location):
    game = "GauntletDarkLegacy"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_all_locations(world: GauntletDarkLegacyWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: GauntletDarkLegacyWorld) -> None:
    print("minimum players: ")
    print(world.options.min_player_level_load.value)
    print(1 > world.options.min_player_level_load.value)
    for _ in get_location_list():
        if (world.options.randomized_realms[_.realm] != 1
                or _.minPlayers > world.options.min_player_level_load):
            continue

        if _.type == 1 and not world.options.chest_randomization: # Chest Locations
            continue
        if _.type == 2 and not world.options.barrel_randomization: # Barrel Locations
            continue
        # if _.type == 3: # Runestone Locations
        #     continue
        if _.type == 4 and not world.options.legend_randomization: # Legend Items
            continue
        if _.type == 5 and not world.options.level_unlock_items: # Level Unlock
           continue
        if _.type == 6 and not world.options.realm_unlock_items: # Realm Unlock
            continue
        if _.type == 7 and not world.options.gargoyle_key_randomization:  # Realm Unlock
            continue
        # if _.type == 8 and not world.options.shard_randomization:  # Realm Unlock
        #     continue

        locations = get_location_names_with_ids([_.name])
        if _.level == "None":
            print("adding non level location: " + _.name)
            region = world.get_region(_.realm)
            region.add_locations(locations, GauntletDarkLegacyLocation)
            continue

        if _.name == 'Town - Lich - Beat Level':
            print("adding win location: " + _.name)

        print("adding level location: " + _.name)
        level_name = _.realm + ' - ' + _.level
        region = world.get_region(level_name)
        region.add_locations(locations, GauntletDarkLegacyLocation)

def create_events(world: GauntletDarkLegacyWorld) -> None:
    fields = world.get_region("Town - Lich")

    fields.add_event("Lich defeated", "Victory", location_type=GauntletDarkLegacyLocation, item_type=items.GauntletDarkLegacyItem)