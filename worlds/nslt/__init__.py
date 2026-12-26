from random import choice
from typing import Any, Optional

from BaseClasses import MultiWorld, Item, CollectionState, Region
from worlds.AutoWorld import World, WebWorld
from worlds.nslt.data import GAME_NAME, nslt_starting_levels, L_HEAVY_HEADS, L_AQUEDUCTS, L_CARNIVAL_COURT
from worlds.nslt.items import nslt_item_table, create_items, get_random_item_names, junk_weights, create_single, \
    NewSuperLuckysTaleItem
from worlds.nslt.locations import nslt_locs, NewSuperLuckysTaleLocation
from worlds.nslt.options import NewSuperLuckysTaleOptions, nslt_option_groups
from worlds.nslt.regions import create_regions
from worlds.nslt.rules import set_rules


class NewSuperLuckyTaleWeb(WebWorld):
    theme = "grass"
    option_groups = nslt_option_groups


class NewSuperLuckysTaleWorld(World):
    """
    Join Lucky on his thrilling journey through the Book of Ages,
    a magical artifact that opens doors to amazing worlds.
    Meet new friends, explore exciting lands,
    and recover the missing pages from the evil sorcerer Jinx and his villainous family,
    the dreaded Kitty Litter.
    """
    game = GAME_NAME
    options_dataclass = NewSuperLuckysTaleOptions
    options: NewSuperLuckysTaleOptions
    topology_present = True
    item_name_to_id = {name: item.code for name, item in nslt_item_table.items()}
    location_name_to_id = {name: location.code for name, location in nslt_locs.items()}
    ut_can_gen_without_yaml = True

    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)
        self.is_ut = None
        self.itempool = []
        self.starting_level = ""

    def handle_ut_yamless(self, slot_data: Optional[dict[str, Any]]) -> Optional[dict[str, Any]]:
        if self.is_ut and not slot_data:
            slot_data = self.multiworld.re_gen_passthrough[self.game]
        if not slot_data:
            return None
        self.options.include_foxington.value = slot_data["IncludeFoxington"]
        self.options.require_bosses.value = slot_data["RequireBosses"]
        self.options.foxington_medals.value = slot_data["FoxingtonMedals"]
        self.options.boss_pages.value = slot_data["BossClovers"]
        self.options.extra_pages.value = slot_data["ExtraClovers"]
        self.options.move_rando.value = slot_data["MoveRando"]
        self.starting_level = slot_data["StartingLevel"]
        return slot_data

    def get_filler_item_name(self) -> str:
        return get_random_item_names(self.random, 1, junk_weights)[0]

    def create_item(self, name: str) -> Item:
        return create_single(name, self)

    def generate_early(self):
        self.is_ut = (hasattr(self.multiworld, "re_gen_passthrough")
                      and isinstance(self.multiworld.re_gen_passthrough, dict)
                      and self.game in self.multiworld.re_gen_passthrough)
        if self.is_ut:
            self.handle_ut_yamless(None)
            return
        if not self.starting_level:
            self.starting_level = self.random.choice(nslt_starting_levels)
            #print(self.starting_level)

    def create_regions(self):
        create_regions(self)

    def create_items(self):
        create_items(self)

    def create_event(self, region_name: str, event_loc_name: str, event_item_name: str) -> None:
        self.get_region(region_name).add_event(
            event_loc_name,
            event_item_name,
            location_type=NewSuperLuckysTaleLocation,
            item_type=NewSuperLuckysTaleItem
        )

    def set_rules(self):
        set_rules(self)

    def fill_slot_data(self) -> dict[str, Any]:
        #self.make_puml()
        return {
            "ModVersion": "1.2.0",
            "IncludeFoxington": self.options.include_foxington.value,
            "FoxingtonMedals": self.options.foxington_medals.value,
            "BossClovers": self.options.boss_pages.value,
            "RequireBosses": self.options.require_bosses.value,
            "ExtraClovers": self.options.extra_pages.value,
            "MoveRando": self.options.move_rando.value,
            "StartingLevel": self.starting_level,
            "DeathLink": self.options.death_link.value,
        }

    def make_puml(self) -> None:
        if self.player_name[0:1].isdigit():
            return

        from Utils import visualize_regions
        temp_state: CollectionState = self.multiworld.get_all_state()
        temp_state.update_reachable_regions(self.player)

        reachable_regions: set[Region] = set(temp_state.reachable_regions[self.player])
        unreachable_regions: set[Region] = set()
        for region in self.multiworld.regions:
            if region not in reachable_regions:
                unreachable_regions.add(region)

        visualize_regions(self.get_region(self.origin_region_name), f"{self.player_name}_world.puml", show_entrance_names=True, regions_to_highlight=unreachable_regions)
