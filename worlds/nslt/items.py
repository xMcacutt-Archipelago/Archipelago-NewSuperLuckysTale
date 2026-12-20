from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from . import NewSuperLuckysTaleWorld

from typing import Optional

from BaseClasses import ItemClassification, Item
from worlds.nslt.data import *

def get_random_item_names(rand, k: int, weights: dict[str, int]) -> str | list[str]:
    random_items = rand.choices(
        list(weights.keys()),
        weights = list(weights.values()),
        k=k)
    return random_items


class NewSuperLuckysTaleItem(Item):
    game: str = GAME_NAME


def create_item(name: str, item_class: ItemClassification, player: int):
    return NewSuperLuckysTaleItem(name, item_class, nslt_item_table[name].code, player)


def create_single(name: str, world: NewSuperLuckysTaleWorld, item_class: ItemClassification = None) -> Item:
    classification = nslt_item_table[name].classification if item_class is None else item_class
    item = create_item(name, classification, world.player)
    world.itempool.append(item)
    return item


def create_multiple(name: str, amount: int, world: NewSuperLuckysTaleWorld, item_class: ItemClassification = None):
    for i in range(amount):
        create_single(name, world, item_class)


def create_items(world: NewSuperLuckysTaleWorld):
    total_location_count = len(world.multiworld.get_unfilled_locations(world.player))

    for name, item in level_unlock_items.items():
        if name.startswith(world.starting_level):
            world.push_precollected(create_item(name, item_class=ItemClassification.progression, player=world.player))
        else:
            create_single(name, world)

    create_multiple(ITEM_CLOVER, world.options.boss_pages.value * 5, world)
    create_multiple(ITEM_CLOVER, world.options.extra_pages.value, world)

    if world.options.include_foxington:
        create_single(ITEM_FOXINGTON_CHIP, world)
        create_single(ITEM_FOXINGTON_LYD, world)
        create_multiple(ITEM_MEDAL, world.options.foxington_medals.value * 3, world)

    if world.options.move_rando:
        for move in Moves:
            create_single(move, world)

    remaining_locations = total_location_count - len(world.itempool)
    junk = get_random_item_names(world.random, remaining_locations, junk_weights)
    for name in junk:
        create_single(name, world, item_class=ItemClassification.filler)
    world.multiworld.itempool += world.itempool


class ItemData:
    def __init__(self, code: Optional[int], classification: ItemClassification):
        self.code = code
        self.classification = classification


level_unlock_items: dict[str, ItemData] = {}
def generate_level_unlock_items():
    level_index = 0
    hub_index = 0
    for hub in nslt_levels:
        for level in hub.levels:
            level_unlock_items[f"{level} - Unlock"] = ItemData(0x101 + level_index, ItemClassification.progression)
            level_index += 1
        level_unlock_items[f"{hub.name} - Fox Holes"] = ItemData(0x151 + hub_index, ItemClassification.progression)
        hub_index += 1
generate_level_unlock_items()


move_items: dict[str, ItemData] = {}
def generate_move_items():
    for i, move in enumerate(Moves):
        move_items[move] = ItemData(0x200 + i, ItemClassification.progression)
generate_move_items()


nslt_item_table: dict[str, ItemData] = {
    ITEM_CLOVER: ItemData(0x1, ItemClassification.progression),
    ITEM_MEDAL: ItemData(0x2, ItemClassification.progression),
    ITEM_HEALTH: ItemData(0x301, ItemClassification.filler),
    ITEM_EXTRA_LIFE: ItemData(0x302, ItemClassification.filler),
    ITEM_FOXINGTON_CHIP: ItemData(0x310, ItemClassification.progression),
    ITEM_FOXINGTON_LYD: ItemData(0x311, ItemClassification.progression),
    **move_items,
    **level_unlock_items,
}


junk_weights = {
    ITEM_HEALTH: 2,
    ITEM_EXTRA_LIFE: 1,
}