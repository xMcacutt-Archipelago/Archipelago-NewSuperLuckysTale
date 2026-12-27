from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, CanReachLocation, CanReachRegion, HasAny, True_, AtLeast
from .data import *
from .options import MoveRandomization

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld


can_double_jump = Has(MOVE_DOUBLE_JUMP, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)], filtered_resolution=True)
can_spin = HasAny(MOVE_SPIN, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)], filtered_resolution=True)
can_burrow = HasAny(MOVE_BURROW, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)], filtered_resolution=True)
can_air_dive = Has(MOVE_AIR_DIVE, options=[OptionFilter(MoveRandomization, MoveRandomization.option_true)], filtered_resolution=True)
true = True_()

def can_reach_letters(level: str):
    return (CanReachLocation(f"{level} - Letter L")
          & CanReachLocation(f"{level} - Letter U")
          & CanReachLocation(f"{level} - Letter C")
          & CanReachLocation(f"{level} - Letter K")
          & CanReachLocation(f"{level} - Letter Y"))

def can_reach_tickets(count: int):
    return AtLeast(count, *[CanReachLocation(f"{L_CARNIVAL_COURT} - {game} Ticket") for game in CarnivalGames])

# | for or
# & for and
# Only Air dive can activate grounded switch targets, the Ground pound punch is also tied to Air dive
# Burrow & Air Dive can both activate fox holes
# The player is expected to know that you can hover slightly with spin
# "Bump Jump" is diving into a wall and jumping right after, it can act like a triple jump. This is not yet being added into AP

#//General Issues!//
# A grounded ground pound exists that can activate switch targets
# We need to think about the possibility of soft-lock letters
# Fox hole code is broken, a new respawn POS is sometimes set when attempting to dive inside the area, this cannot help you exit the area too.
# Spring pads are Fox Holes, they wont work without dive
# Coin challenges can be Infinitely farmed for OOL Coin pages

#//Problematic Levels//
# These levels cannot get a single item without a specific move with 0 sanities.
# Heavy Heads - The door leading to anything needs everything but double jump.
# Piggy Peril - Burrow is essential for base logic.
# Egg Roll - Spin and Air Dive are very essential for progression and puzzles.
# Pungent Paths - You need Burrow to escape the beginning area
# Melon Madness - You need Burrow for everything
# Trapped in Paradise - Burrow | Spin needed for wall levers

locations_rules_lookup = {
    f"{L_HEAVY_HEADS} - Level Page": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Hidden Page": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Coin Page": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Lucky Page": can_reach_letters(L_HEAVY_HEADS),
    f"{L_HEAVY_HEADS} - Letter L": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Letter U": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Letter C": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Letter K": can_air_dive & can_burrow & can_spin,
    f"{L_HEAVY_HEADS} - Letter Y": can_air_dive & can_burrow & can_spin,
    # You need the main 3 abilities to open the gate to the main level, Diamonds and coins can be found before the gate, however.

    f"{L_AQUEDUCTS} - Level Page": can_spin,
    f"{L_AQUEDUCTS} - Hidden Page": can_air_dive,
    f"{L_AQUEDUCTS} - Coin Page": true,
    f"{L_AQUEDUCTS} - Lucky Page": can_reach_letters(L_AQUEDUCTS),
    f"{L_AQUEDUCTS} - Letter L": can_double_jump & can_air_dive, # it is possible to get to this area with only Spin by spinning your tails into the ground collision above the start pos mid-air.
    f"{L_AQUEDUCTS} - Letter U": true,
    f"{L_AQUEDUCTS} - Letter C": true,
    f"{L_AQUEDUCTS} - Letter K": true,
    f"{L_AQUEDUCTS} - Letter Y": can_air_dive & can_burrow,

    f"{L_GO_FETCH} - Level Page": can_air_dive,
    f"{L_GO_FETCH} - Hidden Page": can_burrow | can_air_dive,
    f"{L_GO_FETCH} - Coin Page": true,
    f"{L_GO_FETCH} - Lucky Page": can_reach_letters(L_GO_FETCH),
    f"{L_GO_FETCH} - Letter L": true,
    f"{L_GO_FETCH} - Letter U": true,
    f"{L_GO_FETCH} - Letter C": true,
    f"{L_GO_FETCH} - Letter K": true,
    f"{L_GO_FETCH} - Letter Y": true,

    f"{L_DUNGEON_RUN} - Level Page": true,
    f"{L_DUNGEON_RUN} - Hidden Page": true,
    f"{L_DUNGEON_RUN} - Coin Page": true,
    f"{L_DUNGEON_RUN} - Lucky Page": can_reach_letters(L_DUNGEON_RUN),
    f"{L_DUNGEON_RUN} - Letter L": true,
    f"{L_DUNGEON_RUN} - Letter U": true,
    f"{L_DUNGEON_RUN} - Letter C": true,
    f"{L_DUNGEON_RUN} - Letter K": true,
    f"{L_DUNGEON_RUN} - Letter Y": true,
    # No abilities needed.

    f"{L_PIGGY_PERIL} - Level Page": can_burrow & can_spin, #getting to the ending is a little difficult without double jump.
    f"{L_PIGGY_PERIL} - Hidden Page": can_burrow & can_spin, # You can double Jump to the hidden platform carefully below.
    f"{L_PIGGY_PERIL} - Coin Page": can_burrow,
    f"{L_PIGGY_PERIL} - Lucky Page": can_reach_letters(L_PIGGY_PERIL),
    f"{L_PIGGY_PERIL} - Letter L": can_burrow, # You can spin your tails through the wall and grab the L without Burrow.
    f"{L_PIGGY_PERIL} - Letter U": can_burrow,
    f"{L_PIGGY_PERIL} - Letter C": can_burrow & can_double_jump & can_spin,
    f"{L_PIGGY_PERIL} - Letter K": can_burrow,
    f"{L_PIGGY_PERIL} - Letter Y": can_burrow,
    #it is possible to skip the beginning burrow barrier by double Jumping onto an enemy, Jumping again then spin-hovering over the gate.

    f"{L_EGG_ROLL} - Level Page": can_air_dive & can_burrow & can_spin, #Bump Jump is useful for the second evil chicken to skip Spin and Burrow
    f"{L_EGG_ROLL} - Hidden Page": can_air_dive & can_burrow & (can_spin | can_double_jump), #It's possible to defeat the final horde of enemies with only jump, you need to jump off the bees attacks with the right timing though.
    f"{L_EGG_ROLL} - Coin Page": can_air_dive & can_burrow, #coin page can be coin challenge farmed
    f"{L_EGG_ROLL} - Lucky Page": can_reach_letters(L_EGG_ROLL),
    f"{L_EGG_ROLL} - Letter L": can_spin,
    f"{L_EGG_ROLL} - Letter U": can_spin & can_burrow,
    f"{L_EGG_ROLL} - Letter C": can_burrow & can_air_dive, #The box on the haystack containing the egg can be obtained with Spin, With enough patience, it can be pushed off and obtained with burrow as well.
    f"{L_EGG_ROLL} - Letter K": can_air_dive,
    f"{L_EGG_ROLL} - Letter Y": can_air_dive & can_burrow & (can_spin | can_double_jump), # This is basically logic for the 2nd chicken, you can also pass the chicken with "Bump Jump" & Double Jump
    #The first chicken can be bypassed with a simple double jump and spin hover, the second chicken isn't possible to skip without consecutive 'Bump Jumps'.

    f"{L_RIPE_ROLLER} - Level Page": can_burrow, #With the power of tight damage boosting, you can make it to the end with nothing
    f"{L_RIPE_ROLLER} - Hidden Page": can_burrow | can_air_dive,
    f"{L_RIPE_ROLLER} - Coin Page": can_double_jump | can_burrow, # Coin page can be coin challenge farmed
    f"{L_RIPE_ROLLER} - Lucky Page": can_reach_letters(L_RIPE_ROLLER),
    f"{L_RIPE_ROLLER} - Letter L": true,
    f"{L_RIPE_ROLLER} - Letter U": true,
    f"{L_RIPE_ROLLER} - Letter C": can_air_dive,
    f"{L_RIPE_ROLLER} - Letter K": true,
    f"{L_RIPE_ROLLER} - Letter Y": can_burrow & can_spin,

    f"{L_HARVEST_FESTIVAL} - Level Page": can_burrow & can_spin,
    f"{L_HARVEST_FESTIVAL} - Hidden Page": can_spin | can_double_jump,
    f"{L_HARVEST_FESTIVAL} - Coin Page": can_burrow & can_spin,
    f"{L_HARVEST_FESTIVAL} - Lucky Page": can_reach_letters(L_HARVEST_FESTIVAL),
    f"{L_HARVEST_FESTIVAL} - Letter L": can_burrow,
    f"{L_HARVEST_FESTIVAL} - Letter U": can_burrow,
    f"{L_HARVEST_FESTIVAL} - Letter C": can_burrow,
    f"{L_HARVEST_FESTIVAL} - Letter K": can_burrow & can_spin,
    f"{L_HARVEST_FESTIVAL} - Letter Y": can_burrow & can_spin,

    f"{L_PUNGENT_PATHS} - Level Page": can_burrow & can_spin,
    f"{L_PUNGENT_PATHS} - Hidden Page": can_burrow,
    f"{L_PUNGENT_PATHS} - Coin Page": can_burrow,
    f"{L_PUNGENT_PATHS} - Lucky Page": can_reach_letters(L_PUNGENT_PATHS),
    f"{L_PUNGENT_PATHS} - Letter L": can_burrow,
    f"{L_PUNGENT_PATHS} - Letter U": can_burrow,
    f"{L_PUNGENT_PATHS} - Letter C": can_burrow,
    f"{L_PUNGENT_PATHS} - Letter K": can_burrow & (can_double_jump | can_spin | can_air_dive),
    f"{L_PUNGENT_PATHS} - Letter Y": can_burrow,
    # I'm assuming that you can't escape the starting area without burrow.

    f"{L_8_FOLD_PATH} - Level Page": can_burrow & can_air_dive,
    f"{L_8_FOLD_PATH} - Hidden Page": can_burrow,
    f"{L_8_FOLD_PATH} - Coin Page": can_burrow,
    f"{L_8_FOLD_PATH} - Lucky Page": can_reach_letters(L_8_FOLD_PATH),
    f"{L_8_FOLD_PATH} - Letter L": true,
    f"{L_8_FOLD_PATH} - Letter U": can_burrow,
    f"{L_8_FOLD_PATH} - Letter C": can_burrow,
    f"{L_8_FOLD_PATH} - Letter K": can_burrow,
    f"{L_8_FOLD_PATH} - Letter Y": can_burrow,

    f"{L_LADDER_MATCH} - Level Page": can_spin & can_double_jump,
    f"{L_LADDER_MATCH} - Hidden Page": can_spin & (can_burrow | can_air_dive),
    f"{L_LADDER_MATCH} - Coin Page": can_spin & (can_burrow | can_air_dive | can_double_jump),
    f"{L_LADDER_MATCH} - Lucky Page": can_reach_letters(L_LADDER_MATCH),
    f"{L_LADDER_MATCH} - Letter L": true,
    f"{L_LADDER_MATCH} - Letter U": can_spin,
    f"{L_LADDER_MATCH} - Letter C": can_spin,
    f"{L_LADDER_MATCH} - Letter K": can_spin,
    f"{L_LADDER_MATCH} - Letter Y": can_spin & can_double_jump,

    f"{L_MELON_MADNESS} - Level Page": can_burrow & can_spin,
    f"{L_MELON_MADNESS} - Hidden Page": can_burrow,
    f"{L_MELON_MADNESS} - Coin Page": can_burrow,
    f"{L_MELON_MADNESS} - Lucky Page": can_reach_letters(L_MELON_MADNESS),
    f"{L_MELON_MADNESS} - Letter L": can_burrow,
    f"{L_MELON_MADNESS} - Letter U": can_burrow & can_spin,
    f"{L_MELON_MADNESS} - Letter C": can_burrow,
    f"{L_MELON_MADNESS} - Letter K": can_burrow,
    f"{L_MELON_MADNESS} - Letter Y": can_burrow & can_spin,

    f"{L_PEACEFUL_PLACE} - Level Page": (can_burrow | can_air_dive) & can_spin,
    f"{L_PEACEFUL_PLACE} - Hidden Page": can_burrow,
    f"{L_PEACEFUL_PLACE} - Coin Page": can_burrow | can_spin,
    f"{L_PEACEFUL_PLACE} - Lucky Page": can_reach_letters(L_PEACEFUL_PLACE),
    f"{L_PEACEFUL_PLACE} - Letter L": true,
    f"{L_PEACEFUL_PLACE} - Letter U": true,
    f"{L_PEACEFUL_PLACE} - Letter C": true,
    f"{L_PEACEFUL_PLACE} - Letter K": true,
    f"{L_PEACEFUL_PLACE} - Letter Y": true,

    f"{L_CRAWL_WALK_RUN} - Level Page": can_burrow | can_spin,
    f"{L_CRAWL_WALK_RUN} - Hidden Page": can_spin,
    f"{L_CRAWL_WALK_RUN} - Coin Page": can_spin,
    f"{L_CRAWL_WALK_RUN} - Lucky Page": can_reach_letters(L_CRAWL_WALK_RUN),
    f"{L_CRAWL_WALK_RUN} - Letter L": true,
    f"{L_CRAWL_WALK_RUN} - Letter U": can_spin,
    f"{L_CRAWL_WALK_RUN} - Letter C": true,
    f"{L_CRAWL_WALK_RUN} - Letter K": can_spin,
    f"{L_CRAWL_WALK_RUN} - Letter Y": can_spin,

    f"{L_SECURING_THE_TALENT} - Level Page": can_burrow & can_spin, #Double Jump is recommended but not needed for the DK level segment
    f"{L_SECURING_THE_TALENT} - Hidden Page": can_burrow | can_air_dive,
    f"{L_SECURING_THE_TALENT} - Coin Page": true,
    f"{L_SECURING_THE_TALENT} - Lucky Page": can_reach_letters(L_SECURING_THE_TALENT),
    f"{L_SECURING_THE_TALENT} - Letter L": true,
    f"{L_SECURING_THE_TALENT} - Letter U": can_burrow,
    f"{L_SECURING_THE_TALENT} - Letter C": can_spin,
    f"{L_SECURING_THE_TALENT} - Letter K": true,
    f"{L_SECURING_THE_TALENT} - Letter Y": true,

    f"{L_TRAPPED_IN_PARADISE} - Level Page": can_burrow,
    f"{L_TRAPPED_IN_PARADISE} - Hidden Page": can_air_dive & (can_spin | can_burrow),
    f"{L_TRAPPED_IN_PARADISE} - Coin Page": can_burrow | can_spin,
    f"{L_TRAPPED_IN_PARADISE} - Lucky Page": can_reach_letters(L_TRAPPED_IN_PARADISE),
    f"{L_TRAPPED_IN_PARADISE} - Letter L": can_burrow | can_spin,
    f"{L_TRAPPED_IN_PARADISE} - Letter U": can_burrow | can_spin,
    f"{L_TRAPPED_IN_PARADISE} - Letter C": can_burrow | can_spin,
    f"{L_TRAPPED_IN_PARADISE} - Letter K": can_burrow | can_spin,
    f"{L_TRAPPED_IN_PARADISE} - Letter Y": can_burrow,
    #This is sort of my most unsure logic. aside from that, Burrow may want to be paired with Double Jump or spin anyway for much easier platforming.

    f"{L_THREE_CANON_SALUTE} - Level Page": can_burrow,
    f"{L_THREE_CANON_SALUTE} - Hidden Page": can_burrow,
    f"{L_THREE_CANON_SALUTE} - Coin Page": can_burrow,
    f"{L_THREE_CANON_SALUTE} - Lucky Page": can_reach_letters(L_THREE_CANON_SALUTE),
    f"{L_THREE_CANON_SALUTE} - Letter L": true,
    f"{L_THREE_CANON_SALUTE} - Letter U": true,
    f"{L_THREE_CANON_SALUTE} - Letter C": can_burrow,
    f"{L_THREE_CANON_SALUTE} - Letter K": can_burrow,
    f"{L_THREE_CANON_SALUTE} - Letter Y": can_burrow,

    f"{L_CARNIVAL_COURT} - Level Page": can_reach_tickets(3) & can_spin,
    f"{L_CARNIVAL_COURT} - Hidden Page": can_reach_tickets(1) & can_spin & (can_burrow | can_air_dive),
    f"{L_CARNIVAL_COURT} - Coin Page": can_burrow | can_spin | can_air_dive,
    f"{L_CARNIVAL_COURT} - Lucky Page": can_reach_tickets(2) & can_spin & can_reach_letters(L_CARNIVAL_COURT),
    f"{L_CARNIVAL_COURT} - Letter L": can_reach_tickets(1) & can_spin,
    f"{L_CARNIVAL_COURT} - Letter U": can_reach_tickets(1) & can_spin & (can_burrow | can_air_dive),
    f"{L_CARNIVAL_COURT} - Letter C": can_burrow,
    f"{L_CARNIVAL_COURT} - Letter K": can_burrow,
    f"{L_CARNIVAL_COURT} - Letter Y": can_air_dive,
    f"{L_CARNIVAL_COURT} - {CC_BUMPER} Ticket": true,
    f"{L_CARNIVAL_COURT} - {CC_FORTUNE} Ticket": can_spin,
    f"{L_CARNIVAL_COURT} - {CC_TARGET} Ticket": can_spin & can_air_dive,
    f"{L_CARNIVAL_COURT} - {CC_CHICKEN} Ticket": can_air_dive,
    f"{L_CARNIVAL_COURT} - {CC_WHACK} Ticket": can_air_dive,
    f"{L_CARNIVAL_COURT} - {CC_FIGHT} Ticket": can_burrow | can_air_dive,
    f"{L_CARNIVAL_COURT} - {CC_STRENGTH} Ticket": can_air_dive,

    f"{L_TERROR_TRAIN} - Level Page": can_air_dive,
    f"{L_TERROR_TRAIN} - Hidden Page": can_spin,
    f"{L_TERROR_TRAIN} - Coin Page": true,
    f"{L_TERROR_TRAIN} - Lucky Page": can_reach_letters(L_TERROR_TRAIN),
    f"{L_TERROR_TRAIN} - Letter L": true,
    f"{L_TERROR_TRAIN} - Letter U": can_spin,
    f"{L_TERROR_TRAIN} - Letter C": true,
    f"{L_TERROR_TRAIN} - Letter K": true,
    f"{L_TERROR_TRAIN} - Letter Y": true,

    f"{L_GRAVE_AWAKENING} - Level Page": can_burrow & can_spin, #technically spin can be replaced with Air Dive, but you need to kill a pumpkin enemy OOL by forcing it to fall onto burrow-able ground
    f"{L_GRAVE_AWAKENING} - Hidden Page": can_burrow,
    f"{L_GRAVE_AWAKENING} - Coin Page": true,
    f"{L_GRAVE_AWAKENING} - Lucky Page": can_reach_letters(L_GRAVE_AWAKENING),
    f"{L_GRAVE_AWAKENING} - Letter L": true,
    f"{L_GRAVE_AWAKENING} - Letter U": true,
    f"{L_GRAVE_AWAKENING} - Letter C": true,
    f"{L_GRAVE_AWAKENING} - Letter K": true,
    f"{L_GRAVE_AWAKENING} - Letter Y": can_burrow,

    f"{L_DUNGEON_CRAWL} - Level Page": can_burrow,
    f"{L_DUNGEON_CRAWL} - Hidden Page": can_spin,
    f"{L_DUNGEON_CRAWL} - Coin Page": can_burrow,
    f"{L_DUNGEON_CRAWL} - Lucky Page": can_reach_letters(L_DUNGEON_CRAWL),
    f"{L_DUNGEON_CRAWL} - Letter L": true,
    f"{L_DUNGEON_CRAWL} - Letter U": can_spin | can_burrow, # This can just barely be damage boosted to. but it's both an inconvenient method and angle to approach the U.
    f"{L_DUNGEON_CRAWL} - Letter C": can_burrow,
    f"{L_DUNGEON_CRAWL} - Letter K": can_burrow,
    f"{L_DUNGEON_CRAWL} - Letter Y": can_burrow & can_spin,

    f"Defeat {B_MITTENS}": true,
    f"Defeat {B_TESS}": can_spin,
    f"Defeat {B_BUTTONS}": can_spin,
    f"Defeat {B_MEOWMALADE}": can_spin,
    f"Defeat {B_JINX}": true,

    f"{H_SKY_CASTLE} - {P_SLIDING} 1 - {PAGE}": can_spin,
    f"{H_SKY_CASTLE} - {P_SLIDING} 2 - {PAGE}": can_spin,
    f"{H_SKY_CASTLE} - {P_SLIDING} 3 - {PAGE}": can_spin,
    f"{H_SKY_CASTLE} - {P_SLIDING} 4 - {PAGE}": can_spin,
    f"{H_SKY_CASTLE} - {P_SLIDING} 5 - {PAGE}": can_spin,
    f"{H_SKY_CASTLE} - {P_SLIDING} 6 - {PAGE}": can_spin,

    f"{H_VEGGIE_VILLAGE} - {P_MARBLE} 1 - {PAGE}": true,
    f"{H_VEGGIE_VILLAGE} - {P_MARBLE} 2 - {PAGE}": true,

    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 1 - {PAGE}": can_spin,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 2 - {PAGE}": can_spin,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 3 - {PAGE}": can_spin,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 4 - {PAGE}": can_spin,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 5 - {PAGE}": can_spin,
    f"{H_WRESTFUL_RETREAT} - {P_SLIDING} 6 - {PAGE}": can_spin,

    f"{H_GILLY_ISLAND} - {P_SLIDING} 1 - {PAGE}": can_spin,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 2 - {PAGE}": can_spin,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 3 - {PAGE}": can_spin,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 4 - {PAGE}": can_spin,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 5 - {PAGE}": can_spin,
    f"{H_GILLY_ISLAND} - {P_SLIDING} 6 - {PAGE}": can_spin,

    f"{H_HAUNTINGHAM} - {P_MARBLE} 1 - {PAGE}": true,
    f"{H_HAUNTINGHAM} - {P_MARBLE} 2 - {PAGE}": true,

    f"{C_STEP} - {MEDAL}": can_double_jump,
    f"{C_STEP} - {HOT_DOG}": can_spin | can_burrow | can_air_dive,
    f"{C_AFRAID} - {MEDAL}": can_double_jump & (can_burrow | can_spin),
    f"{C_AFRAID} - {HOT_DOG}": can_double_jump & (can_burrow | can_spin | can_air_dive),
    f"{C_NOWHERE} - {MEDAL}": can_double_jump | can_spin, #doing this level with only dive is possible, but insane work after the checkpoint.
    f"{C_NOWHERE} - {HOT_DOG}": (can_double_jump & can_burrow) | can_spin,
    f"{C_PRESSURE} - {MEDAL}": can_burrow,
    f"{C_PRESSURE} - {HOT_DOG}": can_burrow,
    f"{C_JUMP} - {MEDAL}": true,
    f"{C_JUMP} - {HOT_DOG}": can_spin | can_burrow | can_air_dive,
    f"{C_TOP_THAT} - {MEDAL}": can_spin,
    f"{C_TOP_THAT} - {HOT_DOG}": can_spin,
    f"{C_DIG} - {MEDAL}": can_spin,
    f"{C_DIG} - {HOT_DOG}": can_spin | can_burrow | can_air_dive,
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
    f"{B_TIME} - {MEDAL}": can_spin,
    f"{B_TIME} - {HOT_DOG}": can_spin,
    f"{B_FLUFFLE} - {MEDAL}": can_spin,
    f"{B_FLUFFLE} - {HOT_DOG}": can_spin | can_air_dive,
    f"{B_WRIGGLEMANIA} - {MEDAL}": true,
    f"{B_WRIGGLEMANIA} - {HOT_DOG}": can_spin | can_air_dive,
}


def set_rules(world: NewSuperLuckysTaleWorld):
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
            if world.options.move_rando:
                rule = rule & (can_burrow | can_air_dive)
            world.set_rule(puzzle_entrance, rule)

    if world.options.include_foxington:
        for sub_region, levels in nslt_foxington.items():
            if sub_region == "Lyd - Fox Holes":
                region_entrance = world.get_entrance(f"{H_FOXINGTON} -> Lyd - Fox Holes")
                rule = Has(ITEM_FOXINGTON_LYD)
                if world.options.move_rando:
                    rule = rule & (can_burrow | can_air_dive)
                world.set_rule(region_entrance, rule)
            if sub_region == "CH1P - Fox Holes":
                region_entrance = world.get_entrance(f"{H_FOXINGTON} -> CH1P - Fox Holes")
                rule = Has(ITEM_FOXINGTON_CHIP)
                if world.options.move_rando:
                    rule = rule & (can_burrow | can_air_dive)
                world.set_rule(region_entrance, rule)
            if sub_region == "Warrior - Fox Holes":
                for level_index, level in enumerate(levels):
                    region_entrance = world.get_entrance(f"Warrior - Fox Holes -> {level}")
                    rule = Has(ITEM_MEDAL, world.options.foxington_medals.value * (level_index + 1))
                    if world.options.move_rando:
                        rule = rule & (can_burrow | can_air_dive)
                    world.set_rule(region_entrance, rule)

    for location_name, rule in locations_rules_lookup.items():
        try:
            world.set_rule(world.get_location(location_name), rule)
        except Exception as e:
            #print(getattr(e, 'message', repr(e)))
            pass

    completion_rule = CanReachRegion(B_JINX)
    if world.options.require_bosses and world.options.include_foxington:
        completion_rule = completion_rule & CanReachRegion(B_WRIGGLEMANIA)
    world.set_completion_rule(completion_rule)
