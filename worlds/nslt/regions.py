from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region, Entrance
from .data import nslt_levels, H_SKY_CASTLE, nslt_foxington, H_FOXINGTON, B_JINX
from .locations import create_locations

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld


def create_region(world: NewSuperLuckysTaleWorld, name: str) -> Region:
    region = Region(name, world.player, world.multiworld)
    create_locations(world, region)
    world.multiworld.regions.append(region)
    return region


def connect_regions(world: NewSuperLuckysTaleWorld, source: str, target: str) -> None:
    source_region: Region = world.get_region(source)
    target_region: Region = world.get_region(target)
    source_region.connect(target_region, name=f"{source} -> {target}")


def create_regions(world: NewSuperLuckysTaleWorld):
    create_region(world, "Menu")

    for hub in nslt_levels:
        create_region(world, hub.name)
        connect_regions(world, "Menu", hub.name)

        for level in hub.levels:
            create_region(world, level)
            connect_regions(world, hub.name, level)

        for puzzle in hub.puzzles:
            create_region(world, f"{hub.name} - {puzzle}")
            connect_regions(world, hub.name, f"{hub.name} - {puzzle}")

        create_region(world, hub.boss)
        connect_regions(world, hub.name, hub.boss)

    create_region(world, H_FOXINGTON)
    connect_regions(world, "Menu", H_FOXINGTON)
    for sub_region, levels in nslt_foxington.items():
        create_region(world, sub_region)
        connect_regions(world, H_FOXINGTON, sub_region)
        for level in levels:
            create_region(world, level)
            connect_regions(world, sub_region, level)

    world.create_event(B_JINX, f"Defeat {B_JINX}", "Victory")
