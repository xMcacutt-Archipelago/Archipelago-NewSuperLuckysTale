from dataclasses import dataclass

from Options import DeathLink, OptionGroup, Toggle, Visibility, PerGameCommonOptions, Range, Choice


class IncludeFoxington(Toggle):
    """
    Whether to include the Foxington levels.
    Marble levels are locked behind an unlock item for the Foxington hub.
    CH1P levels are locked behind an unlock item for the Foxington hub.
    The three boss levels are locked behind obtaining some number of medals from the multiworld.
    """
    display_name = "Include Foxington"


class FoxingtonMedalRequirement(Range):
    """
    Number of medals required to unlock each boss in Foxington
    """
    range_start = 3
    range_end = 5
    default = 5


class BossCloverRequirement(Range):
    """
    Number of clovers needed to unlock each boss
    """
    display_name = "Boss Clover Requirement"
    range_start = 15
    range_end = 25
    default = 20


class ExtraClovers(Range):
    """
    Number of additional clovers to add to the item pool

    WARNING: Setting this high will reduce the filler and make you game much shorter.
    """
    display_name = "Extra Clovers"
    range_start = 0
    range_end = 40


class RequireBosses(Toggle):
    """
    Whether completing bosses is required to unlock the Jinx door.

    If "Include Foxington" is enabled, Wrigglemania must also be completed
    """
    display_name = "Require Bosses"


nslt_option_groups = [
    OptionGroup("Goal Options", [
        BossCloverRequirement,
        RequireBosses,
        ExtraClovers,
    ]),
    OptionGroup("Foxington Options", [
        IncludeFoxington,
        FoxingtonMedalRequirement,
    ]),
    OptionGroup("DeathLink", [
        DeathLink
    ])
]

@dataclass
class NewSuperLuckysTaleOptions(PerGameCommonOptions):
    include_foxington: IncludeFoxington
    foxington_medals: FoxingtonMedalRequirement
    require_bosses: RequireBosses
    boss_clovers: BossCloverRequirement
    extra_clovers: ExtraClovers
    death_link: DeathLink