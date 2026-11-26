from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

class GauntletDarkLegacy(WebWorld):
    game = "Gauntlet Dark Legacy"
    theme = "grassFlowers"

    setup_en = Tutorial(
        "Setup Guide",
        "A guide to setting up Gauntlet Dark Legacy for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["Levoni"],
    )

    tutorials = [setup_en]
