from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has, CanReachLocation, CanReachRegion
from .data import *

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld


def set_rules(world: NewSuperLuckysTaleWorld):
    rules_lookup = {}

    for hub_index, hub in enumerate(nslt_levels):
        for level in hub.levels:
            if level != world.starting_level:
                level_entrance = world.get_entrance(f"{hub.name} -> {level}")
                rule = Has(f"{level} - Unlock")
                world.set_rule(level_entrance, rule)

        boss_entrance = world.get_entrance(f"{hub.name} -> {hub.boss}")
        rule = Has(ITEM_CLOVER, world.options.boss_clovers.value * (hub_index + 1))
        world.set_rule(boss_entrance, rule)

        for puzzle in hub.puzzles:
            puzzle_entrance = world.get_entrance(f"{hub.name} -> {hub.name} - {puzzle}")
            rule = Has(f"{hub.name} - Fox Holes")
            world.set_rule(puzzle_entrance, rule)

    for sub_region, levels in nslt_foxington.items():
        if sub_region == "Lyd - Fox Holes":
            region_entrance = world.get_entrance(f"{H_FOXINGTON} -> Lyd - Fox Holes")
            rule = Has(ITEM_FOXINGTON_LYD)
            world.set_rule(region_entrance, rule)
        if sub_region == "CH1P - Fox Holes":
            region_entrance = world.get_entrance(f"{H_FOXINGTON} -> CH1P - Fox Holes")
            rule = Has(ITEM_FOXINGTON_CHIP)
            world.set_rule(region_entrance, rule)
        if sub_region == "Warrior - Fox Holes":
            for level_index, level in enumerate(levels):
                region_entrance = world.get_entrance(f"Warrior - Fox Holes -> {level}")
                rule = Has(ITEM_MEDAL, world.options.foxington_medals.value * (level_index + 1))
                world.set_rule(region_entrance, rule)

    completion_rule = CanReachRegion(B_JINX)
    if world.options.require_bosses and world.options.include_foxington:
        completion_rule = completion_rule & CanReachRegion(B_WRIGGLEMANIA)
    world.set_completion_rule(completion_rule)
