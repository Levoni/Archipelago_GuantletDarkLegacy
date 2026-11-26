from __future__ import annotations

from typing import TYPE_CHECKING

from docutils.writers import null

from BaseClasses import Item, ItemClassification

import json
from pathlib import Path

if TYPE_CHECKING:
    from .world import GauntletDarkLegacyWorld

class ItemData:
    name: str
    id: int
    priority: int
    category: str
    def __init__(self, **kwargs):
        self.name: str = kwargs["name"]
        self.id: int = kwargs["id"]
        self.priority: int = kwargs["priority"]
        self.category: str = kwargs["category"]

def get_item_data() -> list[ItemData]:
    file_path = Path(__file__).parent / "data" / "archipelago_items.json"
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return [ItemData(**item) for item in data["items"]]

def get_item_name_to_id():
    item_data = get_item_data()
    item_dict = {}
    for i in item_data:
        item_dict[i.name] = i.id
    return item_dict

def get_item_clasification():
    item_data = get_item_data()
    item_dict = {}
    for i in item_data:
        classification = ItemClassification.filler
        if i.priority == 1:
            classification = ItemClassification.useful
        elif i.priority == 2:
            classification = ItemClassification.progression
        elif i.priority == 3:
            classification = ItemClassification.trap
        item_dict[i.name] = classification
    return item_dict

ITEM_NAME_TO_ID = get_item_name_to_id()

DEFAULT_ITEM_CLASSIFICATIONS = get_item_clasification()

class GauntletDarkLegacyItem(Item):
    game = "GauntletDarkLegacy"


def get_random_filler_item_name(world: GauntletDarkLegacyWorld) -> str:
    random_value = world.random.randint(0, 99)
    if random_value < 10:
        filler_items = [name for name, classification in DEFAULT_ITEM_CLASSIFICATIONS.items() if
                        classification == ItemClassification.trap]
        itemName = world.random.choice(filler_items)
        return itemName

    if random_value < 30:
        filler_items = [name for name, classification in DEFAULT_ITEM_CLASSIFICATIONS.items() if
                        classification == ItemClassification.useful]
        itemName = world.random.choice(filler_items)
        return itemName

    filler_items = [name for name, classification in DEFAULT_ITEM_CLASSIFICATIONS.items() if
                    classification == ItemClassification.filler]
    itemName = world.random.choice(filler_items)
    return itemName


def create_item_with_correct_classification(world: GauntletDarkLegacyWorld, name: str) -> GauntletDarkLegacyItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return GauntletDarkLegacyItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: GauntletDarkLegacyWorld) -> None:
    item_data = get_item_data()
    itempool = [
        world.create_item("Rune A1"),
        world.create_item("Rune A2"),
        world.create_item("Rune A3"),
        world.create_item("Rune B1"),
        world.create_item("Rune B2"),
        world.create_item("Rune B3"),
        world.create_item("Rune C1"),
        world.create_item("Rune C2"),
        world.create_item("Rune C3"),
        world.create_item("Rune D1"),
        world.create_item("Rune D2"),
        world.create_item("Rune D3"),
        world.create_item("Rune E1"),
    ]

    # Randomizes Mirror shards that are in realms.
    filtered_shards = filter(lambda item: item.category == "Mirror Shard", item_data)
    if world.options.shard_randomization:
        for shard in filtered_shards:
            itempool.append(world.create_item(shard.name))
            # if  world.options.randomized_realms[shard.name.split(" ")[-1]] == 1:
            #     print("adding shard: " + shard.name)
            #     itempool.append(world.create_item(shard.name))
            # else:
            #     world.push_precollected(world.create_item(shard.name))
    else: # Grant all mirror shards. Look into granting only one in realms you can access and then making the location vanilla
        print("Granting all mirror shards")
        # Grant shards that aren't in ralms that would be available

        world.push_precollected(world.create_item("Mirror Shard - Town"))
        world.push_precollected(world.create_item("Mirror Shard - Mountain"))
        world.push_precollected(world.create_item("Mirror Shard - Castle"))
        world.push_precollected(world.create_item("Mirror Shard - Sky"))
        world.push_precollected(world.create_item("Mirror Shard - Forest"))
        world.push_precollected(world.create_item("Mirror Shard - Desert"))
        world.push_precollected(world.create_item("Mirror Shard - Ice"))
        world.push_precollected(world.create_item("Mirror Shard - Dream"))

    # Randomize Gargoyle keys when setting is on. Add Necessary keys depending on what Realms are selected.
    if world.options.gargoyle_key_randomization:
        print("adding gargoyle key items")
        # Grant Serpent keys if none of the tower realms where they exist are selected
        if (world.options.randomized_realms["Town"] == 0
            and world.options.randomized_realms["Mountain"] == 0):
            for _ in range(12):
                starting_key_item = world.create_item("Serpent Gargoyle Key")
                world.push_precollected(starting_key_item)
        else:
            for i in range(12):
                itempool.append(world.create_item("Serpent Gargoyle Key"))
        # Grant Eagle keys if none of the tower or west wing realms where they exist are selected
        if (world.options.randomized_realms["Town"] == 0
            and world.options.randomized_realms["Mountain"] == 0
            and world.options.randomized_realms["Castle"] == 0
            and world.options.randomized_realms["Sky"] == 0
            and world.options.randomized_realms["Forest"] == 0):
            for _ in range(20):
                starting_key_item = world.create_item("Eagle Gargoyle Key")
                world.push_precollected(starting_key_item)
        else:
            for i in range(20):
                itempool.append(world.create_item("Eagle Gargoyle Key"))

        for i in range(28):
            itempool.append(world.create_item("Lion Gargoyle Key"))
    else: # Grant all Gargoyle keys when randomization is turned off
        if not world.options.gargoyle_key_randomization:
            for _ in range(12):
                starting_key_item = world.create_item("Serpent Gargoyle Key")
                world.push_precollected(starting_key_item)
            for _ in range(20):
                starting_key_item = world.create_item("Eagle Gargoyle Key")
                world.push_precollected(starting_key_item)
            for _ in range(28):
                starting_key_item = world.create_item("Lion Gargoyle Key")
                world.push_precollected(starting_key_item)

    # Add Legend Items when setting is on
    filtered_legend_items = filter(lambda item: item.category == "Legend Item", item_data)
    if world.options.legend_randomization:
        print("adding legend items")
        for legend in filtered_legend_items:
            itempool.append(world.create_item(legend.name))
    filtered_realm_unlock = filter(lambda item: item.category == "Realm Unlock", item_data)

    # Add realm unlock items when setting is on
    if world.options.realm_unlock_items:
        print("adding realm unlock items")
        for realm_unlock in filtered_realm_unlock:
            realm_name = realm_unlock.name.split(" ")[0]
            if world.options.randomized_realms[realm_name] == 1:
                print("adding realm unlock item: " + realm_name)
                itempool.append(world.create_item(realm_unlock.name))

    filtered_level_unlock = filter(lambda item: item.category == "Level Unlock", item_data)
    # Add Level unlock items when setting is on
    if world.options.level_unlock_items:
        for level_unlock in filtered_level_unlock:
            realm_name = level_unlock.name.split(" ")[0] # Town - Town Unlock
            if world.options.randomized_realms[realm_name] == 1:
                print("adding level unlock item: " + level_unlock.name)
                itempool.append(world.create_item(level_unlock.name))
    else:
        for level_unlock in filtered_level_unlock:
            realm_name = level_unlock.name.split(" ")[0]
            if world.options.randomized_realms[realm_name] == 1:
                level_name = level_unlock.name[0:-7]
                try:
                    level_location = world.get_location(level_name)
                except KeyError:
                    level_location = None
                if level_location is not None:
                    connection_info = 1
                    if connection_info.previous is not null:
                        prev_level_location = world.get_location(connection_info.realm + ' - ' + connection_info.title)

            # if level beat location exists
            #   add unlock item for next level location
            #level unlock location: Battlefield - Trenches - Beat Level
            #level unlock item: "Town - Fields Unlock",

    # Fill remaining locations with filler
    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    print(needed_number_of_filler_items)

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    print(itempool)
    world.multiworld.itempool += itempool


    # Grant first level unlock for first available realm
    if world.options.randomized_realms["Town"] == 1:
        world.push_precollected(world.create_item("Town - Fields Unlock"))
        world.push_precollected(world.create_item("Town Realm Unlock"))
    elif world.options.randomized_realms["Mountain"] == 1:
        world.push_precollected(world.create_item("Mountain - Valley Unlock"))
        world.push_precollected(world.create_item("Mountain Realm Unlock"))
    elif world.options.randomized_realms["Castle"] == 1:
        world.push_precollected(world.create_item("Castle - Courtyard Unlock"))
        world.push_precollected(world.create_item("Castle Realm Unlock"))
    elif world.options.randomized_realms["Sky"] == 1:
        world.push_precollected(world.create_item("Sky - Spire Unlock"))
        world.push_precollected(world.create_item("Sky Realm Unlock"))
    elif world.options.randomized_realms["Forest"] == 1:
        world.push_precollected(world.create_item("Forest - Fiend Unlock"))
        world.push_precollected(world.create_item("Forest Realm Unlock"))
    elif world.options.randomized_realms["Desert"] == 1:
        world.push_precollected(world.create_item("Desert - Ruins Unlock"))
        world.push_precollected(world.create_item("Desert Realm Unlock"))
    elif world.options.randomized_realms["Ice"] == 1:
        world.push_precollected(world.create_item("Ice - Docks Unlock"))
        world.push_precollected(world.create_item("Ice Realm Unlock"))
    elif world.options.randomized_realms["Dream"] == 1:
        world.push_precollected(world.create_item("Dream - Carnival Unlock"))
        world.push_precollected(world.create_item("Dream Realm Unlock"))

    # Grant max keys to start to help avoid getting stuck when setting is on
    if world.options.start_with_max_keys:
        print("placing extra keys")
        for _ in range(9):
            starting_key_item = world.create_item("Key")
            world.push_precollected(starting_key_item)