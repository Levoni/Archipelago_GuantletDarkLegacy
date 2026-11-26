from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, OptionDict
from schema import Schema, Optional, And, Or, SchemaError

class StartWithMaxKeys(Toggle):
    """
    Start the game with the maximum number of keys.
    """
    display_name = "Start With Max Keys"

class RandomizedRealms(OptionDict):
    """Realms to be included in randomization. 1 is included 0 in not included."""
    display_name = "Randomized Realms"
    default = {"Town": 1, "Mountain": 0,  "Castle": 0, "Sky":0, "Forest": 0, "Desert": 0, "Ice": 0, "Dream": 0, "Temple":0, "Battlefield": 0, "Underworld": 0}
    schema = Schema(
        {
            str: And(int, lambda n: n == 1 or n == 0,
                     error="Must be 1 or 0 for on or off"),
        }
    )

class MinPlayerLevelLoad(Choice):
    """What Player Count to load the level with. This effects placement and count of objects in the level."""
    display_name = "Minimum Player Level Load"
    option_one = 1
    option_two = 2
    option_three = 3
    option_four = 4
    default = 1

class LevelUnlockItems(Toggle):
    """
    Level will require collecting unlock items instead of unlocking them after beating the previous level.
    Beating a level will also be included as a location to check.
    """
    display_name = "Level Unlock Items"

class RealmUnlockItems(Toggle):
    """
    Realms will require collection unlock items to open them instead of collecting the required crystal amounts.
    Collection the required crystal amounts will be included as a location to check.
    """
    display_name = "Realms Unlock Items"

class ShardItemRandomization(Toggle):
    """
    Mirror shards will be shuffled into the pool instead of being collected after beating each boss.
    """
    display_name = "Mirror Shard Randomization"

class LegendItemRandomization(Toggle):
    """
    Legend items will be randomized into the pool.
    """
    display_name = "Legend Item Randomization"

class GargoyleKeyRandomization(Toggle):
    """
    Gargoyle keys and locations will be shuffled into the pool.
    """
    display_name = "Gargoyle Key Randomization"

class ChestRandomization(Toggle):
    """Chest contents are randomized"""
    display_name = "Chest Randomization"

class BarrelRandomization(Toggle):
    """Barrel contents are randomized"""
    display_name = "Barrel Randomization"


@dataclass
class GauntletDarkLegacyOptions(PerGameCommonOptions):
    start_with_max_keys: StartWithMaxKeys
    randomized_realms: RandomizedRealms
    min_player_level_load: MinPlayerLevelLoad
    level_unlock_items: LevelUnlockItems
    realm_unlock_items: RealmUnlockItems
    shard_randomization: ShardItemRandomization
    legend_randomization: LegendItemRandomization
    gargoyle_key_randomization: GargoyleKeyRandomization
    chest_randomization: ChestRandomization
    barrel_randomization: BarrelRandomization

option_presets = {
    "default": {
        "start_with_max_keys": False,
        "randomized_realms" : {"Town": 1, "Mountain": 0,  "Castle": 0, "Sky":0, "Forest": 0, "Desert": 0, "Ice": 0, "Dream": 0, "Temple":0, "Battlefield": 0, "Underworld": 0},
        "min_player_level_load" : "one",
        "level_unlock_items": False,
        "realm_unlock_items": False,
        "shard_randomization" : False,
        "legend_randomization" : False,
        "gargoyle_key_randomization" : False,
        "chest_randomization" : True,
        "barrel_randomization" : False,
    }
}