from __future__ import annotations

from typing import TYPE_CHECKING

# from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .options import StartWithMaxKeys

if TYPE_CHECKING:
    from .world import GauntletDarkLegacyWorld


def set_all_rules(world: GauntletDarkLegacyWorld):
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: GauntletDarkLegacyWorld):
    pass

def set_all_location_rules(world: GauntletDarkLegacyWorld):
    pass

def set_completion_condition(world: GauntletDarkLegacyWorld):
    # world.set_completion_rule(Has("Victory"))
    world.set_completion_rule(Has("Victory"))
