from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING
from BaseClasses import Location, Region, LocationProgressType
from worlds.nslt.data import *

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld


class NewSuperLuckysTaleLocation(Location):
    game: str = GAME_NAME


@dataclass(frozen=True)
class LocData:
    code: int
    region: str
    progress_type: LocationProgressType = LocationProgressType.DEFAULT


def create_location(player: int, reg: Region, name: str, code: int, progress_type: LocationProgressType = LocationProgressType.DEFAULT):
    location = NewSuperLuckysTaleLocation(player, name, code, reg)
    location.progress_type = progress_type
    reg.locations.append(location)


def create_locations_from_dict(world, loc_dict, reg):
    for (key, data) in loc_dict.items():
        if data.region != reg.name:
            continue
        create_location(world.player, reg, key, data.code)


def create_locations(world: NewSuperLuckysTaleWorld, reg: Region):
    create_locations_from_dict(world, core_level_locs, reg)
    create_locations_from_dict(world, letter_locs, reg)
    create_locations_from_dict(world, boss_locs, reg)
    if world.options.include_foxington:
        create_locations_from_dict(world, foxington_locs, reg)
    create_locations_from_dict(world, puzzle_locs, reg)
    create_locations_from_dict(world, game_locs, reg)


core_level_locs = {}
letter_locs = {}
boss_locs = {}
puzzle_locs = {}
foxington_locs = {}
game_locs = {}


def generate_locs():
    for hub_index, hub in enumerate(nslt_levels):
        for level_index, level in enumerate(hub.levels):
            level_base = 0x100 + hub_index * 0x20 + level_index * 0x4
            core_level_locs[f"{level} - {LEVEL_PAGE}"]  = LocData(level_base + 0, level)
            core_level_locs[f"{level} - {HIDDEN_PAGE}"] = LocData(level_base + 1, level)
            core_level_locs[f"{level} - {COIN_PAGE}"]   = LocData(level_base + 2, level)
            core_level_locs[f"{level} - {LUCKY_PAGE}"]  = LocData(level_base + 3, level)

            letter_base = 0x300 + hub_index * 0x20 + level_index * 5
            for letter_index, letter in enumerate(LETTERS):
                letter_locs[f"{level} - Letter {letter}"] = LocData(letter_base + letter_index, level)

        for puzzle_index, puzzle in enumerate(hub.puzzles):
            puzzle_loc_id = 0x1A0 + hub_index * 0x10
            puzzle_locs[f"{hub.name} - {puzzle} - {PAGE}"]  = LocData(puzzle_loc_id + puzzle_index, f"{hub.name} - {puzzle}")

        for level_index, level in enumerate(nslt_foxington_flat):
            level_base = 0x200 + level_index * 0x2
            foxington_locs[f"{level} - {MEDAL}"]   = LocData(level_base + 0, level)
            foxington_locs[f"{level} - {HOT_DOG}"] = LocData(level_base + 1, level)

        boss_loc = 0x220 + hub_index
        if hub.boss != B_JINX:
            boss_locs[f"Defeat {hub.boss}"] = LocData(boss_loc, hub.boss)

    for game_index, game in enumerate(CarnivalGames):
        game_locs[f"{L_CARNIVAL_COURT} - {game} Ticket"] = LocData(0x230 + game_index, L_CARNIVAL_COURT)


generate_locs()


nslt_locs = {
    **core_level_locs,
    **letter_locs,
    **boss_locs,
    **puzzle_locs,
    **foxington_locs,
    **game_locs
}