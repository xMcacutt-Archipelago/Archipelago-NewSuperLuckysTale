GAME_NAME = "New Super Lucky's Tale"

P_SLIDING = "Sliding Puzzle"
P_MARBLE = "Marble Puzzle"

H_SKY_CASTLE = "Sky Castle"
L_HEAVY_HEADS = "Heavy Heads"
L_AQUEDUCTS = "Aqueducts"
L_GO_FETCH = "Go Fetch"
L_DUNGEON_RUN = "Dungeon Run"
B_MITTENS = "Master Mittens"

H_VEGGIE_VILLAGE = "Veggie Village"
L_PIGGY_PERIL = "Piggy Peril"
L_EGG_ROLL = "Egg Roll"
L_RIPE_ROLLER = "Ripe Rollers"
L_PUNGENT_PATHS = "Pungent Paths"
L_HARVEST_FESTIVAL = "Harvest Festival"
B_TESS = "Tess the Tinker"

H_WRESTFUL_RETREAT = "Wrestful Retreat"
L_8_FOLD_PATH = "8-Fold Path"
L_LADDER_MATCH = "Ladder Match of the Mind"
L_MELON_MADNESS = "Melon Madness"
L_PEACEFUL_PLACE = "Peaceful Place"
L_CRAWL_WALK_RUN = "Crawl Walk Run"
B_BUTTONS = "General Buttons & Lt. Fluffinstuff"

H_GILLY_ISLAND = "Gilly Island"
L_SECURING_THE_TALENT = "Securing the Talent"
L_TRAPPED_IN_PARADISE = "Trapped in Paradise"
L_THREE_CANON_SALUTE = "Three Canon Salute"
B_MEOWMALADE = "Lady Meowmalade"

H_HAUNTINGHAM = "Hauntingham"
L_CARNIVAL_COURT = "Carnival Court"
L_TERROR_TRAIN = "Terror Train"
L_GRAVE_AWAKENING = "Grave Awakening"
L_DUNGEON_CRAWL = "Dungeon Crawl"
B_JINX = "Jinx"

H_FOXINGTON = "Foxington"
C_STEP = "Step By Step"
C_JUMP = "Might As Well Jump"
C_PRESSURE = "Under Pressure"
C_TOP_THAT = "Top That!"
C_DIG = "Can You Dig It?"
C_NOWHERE = "A Road to Nowhere"
C_AFRAID = "I Ain't Afraid"
P_ROLL_ME = "You Roll Me Right Round"
P_LONELY = "Roller of a Lonely Heart"
P_HEELS = "Head Over Heels"
P_REVENGE = "Revenge of the Nerd"
P_ROCK = "I Love Fox and Roll"
P_ROLL_WITH_IT = "Roll With It"
B_FLUFFLE = "The Fluffle Shuffle"
B_TIME = "Gotta Get Back in Time"
B_WRIGGLEMANIA = "Wrigglemania"

ITEM_CLOVER = "Page"
ITEM_MEDAL = "Medal"
ITEM_HEALTH = "Health"
ITEM_EXTRA_LIFE = "Extra Life"
ITEM_FOXINGTON_CHIP = "CH1P - Fox Holes - Foxington"
ITEM_FOXINGTON_LYD = "Lyd - Fox Holes - Foxington"

MOVE_DOUBLE_JUMP = "Double Jump"
MOVE_BURROW = "Burrow"
MOVE_AIR_DIVE = "Air Dive"
MOVE_SPIN = "Tail Swipe"

Moves = [
    MOVE_DOUBLE_JUMP,
    MOVE_BURROW,
    MOVE_AIR_DIVE,
    MOVE_SPIN,
]

LEVEL_PAGE = "Level Page"
HIDDEN_PAGE = "Hidden Page"
COIN_PAGE = "Coin Page"
LUCKY_PAGE = "Lucky Page"
PAGE = "Page"
HOT_DOG = "Hot Dog"
MEDAL = "Medal"
LETTERS = ["L", "U", "C", "K", "Y"]

CC_BUMPER = "Bumper Cars"
CC_FORTUNE = "Fortune Teller"
CC_TARGET = "Target Practice"
CC_CHICKEN = "Chicken Race"
CC_WHACK = "Whack-A-Mole"
CC_FIGHT = "Arena Fight"
CC_STRENGTH = "High Striker"

CarnivalGames = [
    CC_STRENGTH,
    CC_FORTUNE,
    CC_BUMPER,
    CC_CHICKEN,
    CC_TARGET,
    CC_FIGHT,
    CC_WHACK,
]

class NewSupHub:
    name: str
    levels: list[str]
    puzzles: list[str]
    boss: str

    def __init__(self, name, levels, puzzles, boss):
        self.name = name
        self.levels = levels
        self.puzzles = puzzles
        self.boss = boss

# Cannot be starting levels:
# Heavy Heads - The door leading to anything needs everything but double jump.
# Piggy Peril - Burrow is essential for base logic.
# Egg Roll - Spin and Air Dive are very essential for progression and puzzles.
# Pungent Paths - You need Burrow to escape the beginning area
# Melon Madness - You need Burrow for everything
# Trapped in Paradise - Burrow | Spin needed for wall levers
nslt_starting_levels = [
    L_AQUEDUCTS,
    L_GO_FETCH,
    L_DUNGEON_RUN,
    L_RIPE_ROLLER,
    L_8_FOLD_PATH,
    L_LADDER_MATCH,
    L_PEACEFUL_PLACE,
    L_CRAWL_WALK_RUN,
    L_SECURING_THE_TALENT,
    L_THREE_CANON_SALUTE,
    L_CARNIVAL_COURT,
    L_TERROR_TRAIN,
    L_GRAVE_AWAKENING,
    L_DUNGEON_CRAWL,
]

nslt_levels: list[NewSupHub] = [
    NewSupHub(
        name = H_SKY_CASTLE,
        levels = [
            L_HEAVY_HEADS,
            L_AQUEDUCTS,
            L_GO_FETCH,
            L_DUNGEON_RUN,
        ],
        puzzles = [f"{P_SLIDING} {i + 1}" for i in range(6)],
        boss = B_MITTENS,
    ),
    NewSupHub(
        name=H_VEGGIE_VILLAGE,
        levels=[
            L_PIGGY_PERIL,
            L_EGG_ROLL,
            L_RIPE_ROLLER,
            L_PUNGENT_PATHS,
            L_HARVEST_FESTIVAL
        ],
        puzzles=[f"{P_MARBLE} {i + 1}" for i in range(2)],
        boss=B_TESS,
    ),
    NewSupHub(
        name=H_WRESTFUL_RETREAT,
        levels=[
            L_8_FOLD_PATH,
            L_LADDER_MATCH,
            L_MELON_MADNESS,
            L_PEACEFUL_PLACE,
            L_CRAWL_WALK_RUN
        ],
        puzzles=[f"{P_SLIDING} {i + 1}" for i in range(6)],
        boss=B_BUTTONS,
    ),
    NewSupHub(
        name=H_GILLY_ISLAND,
        levels=[
            L_SECURING_THE_TALENT,
            L_TRAPPED_IN_PARADISE,
            L_THREE_CANON_SALUTE,
        ],
        puzzles=[f"{P_SLIDING} {i + 1}" for i in range(6)],
        boss=B_MEOWMALADE,
    ),
    NewSupHub(
        name=H_HAUNTINGHAM,
        levels=[
            L_CARNIVAL_COURT,
            L_TERROR_TRAIN,
            L_GRAVE_AWAKENING,
            L_DUNGEON_CRAWL,
        ],
        puzzles=[f"{P_MARBLE} {i + 1}" for i in range(2)],
        boss=B_JINX,
    ),
]

nslt_foxington = {
    "CH1P - Fox Holes": [
        C_STEP,
        C_AFRAID,
        C_NOWHERE,
        C_PRESSURE,
        C_JUMP,
        C_TOP_THAT,
        C_DIG,
    ],
    "Lyd - Fox Holes": [
        P_ROLL_ME,
        P_ROCK,
        P_HEELS,
        P_ROLL_WITH_IT,
        P_LONELY,
        P_REVENGE,
    ],
    "Warrior - Fox Holes": [
        B_TIME,
        B_FLUFFLE,
        B_WRIGGLEMANIA,
    ]
}

nslt_foxington_flat = [
    C_STEP,
    C_AFRAID,
    C_NOWHERE,
    C_PRESSURE,
    C_JUMP,
    C_TOP_THAT,
    C_DIG,
    P_ROLL_ME,
    P_ROCK,
    P_HEELS,
    P_ROLL_WITH_IT,
    P_LONELY,
    P_REVENGE,
    B_TIME,
    B_FLUFFLE,
    B_WRIGGLEMANIA
]
