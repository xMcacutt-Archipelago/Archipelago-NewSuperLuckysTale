from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, CanReachLocation, CanReachRegion, HasAny, True_
from .data import *
from .options import MoveRandomization

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld


can_double_jump = Has(MOVE_DOUBLE_JUMP, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)])
can_spin = HasAny(MOVE_SPIN, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)])
can_burrow = HasAny(MOVE_BURROW, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)])
can_air_dive = Has(MOVE_AIR_DIVE, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)])
true = True_()

# | for or
# & for and
locations_rules_lookup = {
    f"{L_HEAVY_HEADS} - Level Page": true,
    f"{L_HEAVY_HEADS} - Hidden Page": true,
    f"{L_HEAVY_HEADS} - Coin Page": true,
    f"{L_HEAVY_HEADS} - Lucky Page": true,
    f"{L_HEAVY_HEADS} - Letter L": true,
    f"{L_HEAVY_HEADS} - Letter U": true,
    f"{L_HEAVY_HEADS} - Letter C": true,
    f"{L_HEAVY_HEADS} - Letter K": true,
    f"{L_HEAVY_HEADS} - Letter Y": true,

    f"{L_AQUEDUCTS} - Level Page": true,
    f"{L_AQUEDUCTS} - Hidden Page": true,
    f"{L_AQUEDUCTS} - Coin Page": true,
    f"{L_AQUEDUCTS} - Lucky Page": true,
    f"{L_AQUEDUCTS} - Letter L": true,
    f"{L_AQUEDUCTS} - Letter U": true,
    f"{L_AQUEDUCTS} - Letter C": true,
    f"{L_AQUEDUCTS} - Letter K": true,
    f"{L_AQUEDUCTS} - Letter Y": true,

    f"{L_GO_FETCH} - Level Page": true,
    f"{L_GO_FETCH} - Hidden Page": true,
    f"{L_GO_FETCH} - Coin Page": true,
    f"{L_GO_FETCH} - Lucky Page": true,
    f"{L_GO_FETCH} - Letter L": true,
    f"{L_GO_FETCH} - Letter U": true,
    f"{L_GO_FETCH} - Letter C": true,
    f"{L_GO_FETCH} - Letter K": true,
    f"{L_GO_FETCH} - Letter Y": true,

    f"{L_DUNGEON_RUN} - Level Page": true,
    f"{L_DUNGEON_RUN} - Hidden Page": true,
    f"{L_DUNGEON_RUN} - Coin Page": true,
    f"{L_DUNGEON_RUN} - Lucky Page": true,
    f"{L_DUNGEON_RUN} - Letter L": true,
    f"{L_DUNGEON_RUN} - Letter U": true,
    f"{L_DUNGEON_RUN} - Letter C": true,
    f"{L_DUNGEON_RUN} - Letter K": true,
    f"{L_DUNGEON_RUN} - Letter Y": true,

    f"{L_PIGGY_PERIL} - Level Page": true,
    f"{L_PIGGY_PERIL} - Hidden Page": true,
    f"{L_PIGGY_PERIL} - Coin Page": true,
    f"{L_PIGGY_PERIL} - Lucky Page": true,
    f"{L_PIGGY_PERIL} - Letter L": true,
    f"{L_PIGGY_PERIL} - Letter U": true,
    f"{L_PIGGY_PERIL} - Letter C": true,
    f"{L_PIGGY_PERIL} - Letter K": true,
    f"{L_PIGGY_PERIL} - Letter Y": true,

    f"{L_EGG_ROLL} - Level Page": true,
    f"{L_EGG_ROLL} - Hidden Page": true,
    f"{L_EGG_ROLL} - Coin Page": true,
    f"{L_EGG_ROLL} - Lucky Page": true,
    f"{L_EGG_ROLL} - Letter L": true,
    f"{L_EGG_ROLL} - Letter U": true,
    f"{L_EGG_ROLL} - Letter C": true,
    f"{L_EGG_ROLL} - Letter K": true,
    f"{L_EGG_ROLL} - Letter Y": true,

    f"{L_RIPE_ROLLER} - Level Page": true,
    f"{L_RIPE_ROLLER} - Hidden Page": true,
    f"{L_RIPE_ROLLER} - Coin Page": true,
    f"{L_RIPE_ROLLER} - Lucky Page": true,
    f"{L_RIPE_ROLLER} - Letter L": true,
    f"{L_RIPE_ROLLER} - Letter U": true,
    f"{L_RIPE_ROLLER} - Letter C": true,
    f"{L_RIPE_ROLLER} - Letter K": true,
    f"{L_RIPE_ROLLER} - Letter Y": true,

    f"{L_PUNGENT_PATHS} - Level Page": true,
    f"{L_PUNGENT_PATHS} - Hidden Page": true,
    f"{L_PUNGENT_PATHS} - Coin Page": true,
    f"{L_PUNGENT_PATHS} - Lucky Page": true,
    f"{L_PUNGENT_PATHS} - Letter L": true,
    f"{L_PUNGENT_PATHS} - Letter U": true,
    f"{L_PUNGENT_PATHS} - Letter C": true,
    f"{L_PUNGENT_PATHS} - Letter K": true,
    f"{L_PUNGENT_PATHS} - Letter Y": true,

    f"{L_8_FOLD_PATH} - Level Page": true,
    f"{L_8_FOLD_PATH} - Hidden Page": true,
    f"{L_8_FOLD_PATH} - Coin Page": true,
    f"{L_8_FOLD_PATH} - Lucky Page": true,
    f"{L_8_FOLD_PATH} - Letter L": true,
    f"{L_8_FOLD_PATH} - Letter U": true,
    f"{L_8_FOLD_PATH} - Letter C": true,
    f"{L_8_FOLD_PATH} - Letter K": true,
    f"{L_8_FOLD_PATH} - Letter Y": true,

    f"{L_LADDER_MATCH} - Level Page": true,
    f"{L_LADDER_MATCH} - Hidden Page": true,
    f"{L_LADDER_MATCH} - Coin Page": true,
    f"{L_LADDER_MATCH} - Lucky Page": true,
    f"{L_LADDER_MATCH} - Letter L": true,
    f"{L_LADDER_MATCH} - Letter U": true,
    f"{L_LADDER_MATCH} - Letter C": true,
    f"{L_LADDER_MATCH} - Letter K": true,
    f"{L_LADDER_MATCH} - Letter Y": true,

    f"{L_MELON_MADNESS} - Level Page": true,
    f"{L_MELON_MADNESS} - Hidden Page": true,
    f"{L_MELON_MADNESS} - Coin Page": true,
    f"{L_MELON_MADNESS} - Lucky Page": true,
    f"{L_MELON_MADNESS} - Letter L": true,
    f"{L_MELON_MADNESS} - Letter U": true,
    f"{L_MELON_MADNESS} - Letter C": true,
    f"{L_MELON_MADNESS} - Letter K": true,
    f"{L_MELON_MADNESS} - Letter Y": true,

    f"{L_PEACEFUL_PLACE} - Level Page": true,
    f"{L_PEACEFUL_PLACE} - Hidden Page": true,
    f"{L_PEACEFUL_PLACE} - Coin Page": true,
    f"{L_PEACEFUL_PLACE} - Lucky Page": true,
    f"{L_PEACEFUL_PLACE} - Letter L": true,
    f"{L_PEACEFUL_PLACE} - Letter U": true,
    f"{L_PEACEFUL_PLACE} - Letter C": true,
    f"{L_PEACEFUL_PLACE} - Letter K": true,
    f"{L_PEACEFUL_PLACE} - Letter Y": true,

    f"{L_CRAWL_WALK_RUN} - Level Page": true,
    f"{L_CRAWL_WALK_RUN} - Hidden Page": true,
    f"{L_CRAWL_WALK_RUN} - Coin Page": true,
    f"{L_CRAWL_WALK_RUN} - Lucky Page": true,
    f"{L_CRAWL_WALK_RUN} - Letter L": true,
    f"{L_CRAWL_WALK_RUN} - Letter U": true,
    f"{L_CRAWL_WALK_RUN} - Letter C": true,
    f"{L_CRAWL_WALK_RUN} - Letter K": true,
    f"{L_CRAWL_WALK_RUN} - Letter Y": true,

    f"{L_SECURING_THE_TALENT} - Level Page": true,
    f"{L_SECURING_THE_TALENT} - Hidden Page": true,
    f"{L_SECURING_THE_TALENT} - Coin Page": true,
    f"{L_SECURING_THE_TALENT} - Lucky Page": true,
    f"{L_SECURING_THE_TALENT} - Letter L": true,
    f"{L_SECURING_THE_TALENT} - Letter U": true,
    f"{L_SECURING_THE_TALENT} - Letter C": true,
    f"{L_SECURING_THE_TALENT} - Letter K": true,
    f"{L_SECURING_THE_TALENT} - Letter Y": true,

    f"{L_TRAPPED_IN_PARADISE} - Level Page": true,
    f"{L_TRAPPED_IN_PARADISE} - Hidden Page": true,
    f"{L_TRAPPED_IN_PARADISE} - Coin Page": true,
    f"{L_TRAPPED_IN_PARADISE} - Lucky Page": true,
    f"{L_TRAPPED_IN_PARADISE} - Letter L": true,
    f"{L_TRAPPED_IN_PARADISE} - Letter U": true,
    f"{L_TRAPPED_IN_PARADISE} - Letter C": true,
    f"{L_TRAPPED_IN_PARADISE} - Letter K": true,
    f"{L_TRAPPED_IN_PARADISE} - Letter Y": true,

    f"{L_THREE_CANON_SALUTE} - Level Page": true,
    f"{L_THREE_CANON_SALUTE} - Hidden Page": true,
    f"{L_THREE_CANON_SALUTE} - Coin Page": true,
    f"{L_THREE_CANON_SALUTE} - Lucky Page": true,
    f"{L_THREE_CANON_SALUTE} - Letter L": true,
    f"{L_THREE_CANON_SALUTE} - Letter U": true,
    f"{L_THREE_CANON_SALUTE} - Letter C": true,
    f"{L_THREE_CANON_SALUTE} - Letter K": true,
    f"{L_THREE_CANON_SALUTE} - Letter Y": true,

    f"{L_CARNIVAL_COURT} - Level Page": true,
    f"{L_CARNIVAL_COURT} - Hidden Page": true,
    f"{L_CARNIVAL_COURT} - Coin Page": true,
    f"{L_CARNIVAL_COURT} - Lucky Page": true,
    f"{L_CARNIVAL_COURT} - Letter L": true,
    f"{L_CARNIVAL_COURT} - Letter U": true,
    f"{L_CARNIVAL_COURT} - Letter C": true,
    f"{L_CARNIVAL_COURT} - Letter K": true,
    f"{L_CARNIVAL_COURT} - Letter Y": true,

    f"{L_TERROR_TRAIN} - Level Page": true,
    f"{L_TERROR_TRAIN} - Hidden Page": true,
    f"{L_TERROR_TRAIN} - Coin Page": true,
    f"{L_TERROR_TRAIN} - Lucky Page": true,
    f"{L_TERROR_TRAIN} - Letter L": true,
    f"{L_TERROR_TRAIN} - Letter U": true,
    f"{L_TERROR_TRAIN} - Letter C": true,
    f"{L_TERROR_TRAIN} - Letter K": true,
    f"{L_TERROR_TRAIN} - Letter Y": true,

    f"{L_GRAVE_AWAKENING} - Level Page": true,
    f"{L_GRAVE_AWAKENING} - Hidden Page": true,
    f"{L_GRAVE_AWAKENING} - Coin Page": true,
    f"{L_GRAVE_AWAKENING} - Lucky Page": true,
    f"{L_GRAVE_AWAKENING} - Letter L": true,
    f"{L_GRAVE_AWAKENING} - Letter U": true,
    f"{L_GRAVE_AWAKENING} - Letter C": true,
    f"{L_GRAVE_AWAKENING} - Letter K": true,
    f"{L_GRAVE_AWAKENING} - Letter Y": true,

    f"{L_DUNGEON_CRAWL} - Level Page": true,
    f"{L_DUNGEON_CRAWL} - Hidden Page": true,
    f"{L_DUNGEON_CRAWL} - Coin Page": true,
    f"{L_DUNGEON_CRAWL} - Lucky Page": true,
    f"{L_DUNGEON_CRAWL} - Letter L": true,
    f"{L_DUNGEON_CRAWL} - Letter U": true,
    f"{L_DUNGEON_CRAWL} - Letter C": true,
    f"{L_DUNGEON_CRAWL} - Letter K": true,
    f"{L_DUNGEON_CRAWL} - Letter Y": true,
    
    f"Defeat {B_MITTENS}": true,
    f"Defeat {B_TESS}": true,
    f"Defeat {B_BUTTONS}": true,
    f"Defeat {B_MEOWMALADE}": true,
    f"Defeat {B_JINX}": true,
    
    f"{H_SKY_CASTLE} - {P_SLIDING} 1 - {PAGE}": true,
    f"{H_SKY_CASTLE} - {P_SLIDING} 2 - {PAGE}": true,
    f"{H_SKY_CASTLE} - {P_SLIDING} 3 - {PAGE}": true,
    f"{H_SKY_CASTLE} - {P_SLIDING} 4 - {PAGE}": true,
    f"{H_SKY_CASTLE} - {P_SLIDING} 5 - {PAGE}": true,
    f"{H_SKY_CASTLE} - {P_SLIDING} 6 - {PAGE}": true,

    f"{H_VEGGIE_VILLAGE} - {P_MARBLE} 1 - {PAGE}": true,
    f"{H_VEGGIE_VILLAGE} - {P_MARBLE} 2 - {PAGE}": true,

    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 1 - {PAGE}": true,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 2 - {PAGE}": true,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 3 - {PAGE}": true,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 4 - {PAGE}": true,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 5 - {PAGE}": true,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 6 - {PAGE}": true,

    f"{H_GILLY_ISLAND} - {P_SLIDING} 1 - {PAGE}": true,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 2 - {PAGE}": true,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 3 - {PAGE}": true,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 4 - {PAGE}": true,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 5 - {PAGE}": true,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 6 - {PAGE}": true,
    
    f"{H_HAUNTINGHAM} - {P_MARBLE} 1 - {PAGE}": true,
    f"{H_HAUNTINGHAM} - {P_MARBLE} 2 - {PAGE}": true,

    f"{C_STEP} - {MEDAL}": true,
    f"{C_STEP} - {HOT_DOG}": true,
    f"{C_AFRAID} - {MEDAL}": true,
    f"{C_AFRAID} - {HOT_DOG}": true,
    f"{C_NOWHERE} - {MEDAL}": true,
    f"{C_NOWHERE} - {HOT_DOG}": true,
    f"{C_PRESSURE} - {MEDAL}": true,
    f"{C_PRESSURE} - {HOT_DOG}": true,
    f"{C_JUMP} - {MEDAL}": true,
    f"{C_JUMP} - {HOT_DOG}": true,
    f"{C_TOP_THAT} - {MEDAL}": true,
    f"{C_TOP_THAT} - {HOT_DOG}": true,
    f"{C_DIG} - {MEDAL}": true,
    f"{C_DIG} - {HOT_DOG}": true,
    f"{P_ROLL_ME} - {MEDAL}": true,
    f"{P_ROLL_ME} - {HOT_DOG}": true,
    f"{P_ROCK} - {MEDAL}": true,
    f"{P_ROCK} - {HOT_DOG}": true,
    f"{P_HEELS} - {MEDAL}": true,
    f"{P_HEELS} - {HOT_DOG}": true,
    f"{P_ROLL_WITH_IT} - {MEDAL}": true,
    f"{P_ROLL_WITH_IT} - {HOT_DOG}": true,
    f"{P_LONELY} - {MEDAL}": true,
    f"{P_LONELY} - {HOT_DOG}": true,
    f"{P_REVENGE} - {MEDAL}": true,
    f"{P_REVENGE} - {HOT_DOG}": true,
    f"{B_TIME} - {MEDAL}": true,
    f"{B_TIME} - {HOT_DOG}": true,
    f"{B_FLUFFLE} - {MEDAL}": true,
    f"{B_FLUFFLE} - {HOT_DOG}": true,
    f"{B_WRIGGLEMANIA} - {MEDAL}": true,
    f"{B_WRIGGLEMANIA} - {HOT_DOG}": true,
}


def set_rules(world: NewSuperLuckysTaleWorld):
    rules_lookup = {}

    for hub_index, hub in enumerate(nslt_levels):
        for level in hub.levels:
            if level != world.starting_level:
                level_entrance = world.get_entrance(f"{hub.name} -> {level}")
                rule = Has(f"{level} - Unlock")
                world.set_rule(level_entrance, rule)

        boss_entrance = world.get_entrance(f"{hub.name} -> {hub.boss}")
        rule = Has(ITEM_CLOVER, world.options.boss_pages.value * (hub_index + 1))
        world.set_rule(boss_entrance, rule)

        for puzzle in hub.puzzles:
            puzzle_entrance = world.get_entrance(f"{hub.name} -> {hub.name} - {puzzle}")
            rule = Has(f"{hub.name} - Fox Holes")
            world.set_rule(puzzle_entrance, rule)

    if world.options.include_foxington:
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
