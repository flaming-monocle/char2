from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import QWidget


class Constructor(QObject):
    def __init__(self, name, tooltip, mainStat, saves, hitDie, details):
        self.name = name
        self.tooltip = tooltip
        self.mainStat = mainStat
        self.save1 = saves[0]
        self.save2 = saves[1]
        self.hitDie = hitDie
        self.details = details


class Classes(QWidget):
    def __init__(self):
        super().__init__()

        Artificer = Constructor(
            "Artificer",
            "A Magical Crafter and Inventor of Wonders",
            "Intelligence",
            ["INT, CON"],
            8,
            "Artificers use ingenuity and magic to unlock extraordinary capabilities in objects.",
        )
        self.Barbarian = Constructor(
            "Barbarian",
            "A Fierce Warrior of Primal Rage",
            "Strength",
            ["STR," "CON"],
            12,
            "Barbarians are mighty warriors who are powered by primal forces of the multiverse that manifest as a Rage.",
        )
        self.Bard = Constructor(
            "Bard",
            "An Inspiring Performer of Music, Dance, and Magic",
            "Charisma",
            ["DEX", "CHA"],
            8,
            "Bards are experts art inspiring others, soothing hurts, disheartening foes, and creating illusions",
        )
        self.Cleric = Constructor(
            "Cleric",
            "A Miraculous Priest of Divine Power",
            "Wisdom",
            ["WIS", "CHA"],
            8,
            "Clerics can reach out to the divine magic of the Outer Planes and channel it to bolster people and battle foes.",
        )
        self.Druid = Constructor(
            "Druid",
            "A Nature Priest of Primal Power",
            "Wisdom",
            ["INT", "WIS"],
            8,
            "Druids call on the forces of nature, harnessing magic ot heal, transform int oanimals, and wield elemental destruction.",
        )
        self.Fighter = Constructor(
            "Fighter",
            "A Master of All Arms and Armor",
            "Strength or Dexterity",
            ["STR", "CON"],
            10,
            "Fighters all share an unparalleled prowess with weapons and armor, and are well acquainted with death - both meting it out and defying it.",
        )
        self.Monk = Constructor(
            "Monk",
            "A Martial Artist of Supernatural Focus",
            "Dexterity & Wisdom",
            ["STR", "DEX"],
            8,
            "Monks focus their internal reservoirs of power to create extraordinary, even supernatural, effects.",
        )
        self.Paladin = Constructor(
            "Paladin",
            "A devout Warrior of Sacred Oaths",
            "Strength & Charisma",
            ["WIS", "CHA"],
            10,
            "Paladins live on the front lines of the cosmic struggle, united by their oaths against the forces of annihilation.",
        )
        self.Ranger = Constructor(
            "Ranger",
            "A Wandering Warrior Imbued with Primal Power",
            "Dexterity & Wisdom",
            ["STR", "DEX"],
            10,
            "Rangers are honed with deadly focus and harness primal powers to protect the world from the ravages of monsters and tyrants.",
        )
        self.Rogue = Constructor(
            "Rogue",
            "A Dexterous Expert in Stealth and Subterfuge",
            "Dexterity",
            ["DEX", "INT"],
            8,
            "Rogues have a knack for finding the solution to just about any problem, prioritizing subtle strikes over brute strength.",
        )
        self.Sorcerer = Constructor(
            "Sorcerer",
            "A Dazzling Mage filled with Innate Magic",
            "Charisma",
            ["CON", "CHA"],
            6,
            "Sorcerers harness and channel the raw, roiling power of innate magic that is stamped into their very being.",
        )
        self.Warlock = Constructor(
            "Warlock",
            "An Occultist Empowered by Otherworldly Pacts",
            "Charisma",
            ["WIS", "CHA"],
            8,
            "Warlocks quest for knowledge that lies hidden in the fabric of the multiverse, piecing together arcane secrets to bolster their own power.",
        )
        self.Wizard = Constructor(
            "Wizard",
            "A Scholarly Magic-User of Arcane Power",
            "Intelligence",
            ["INT", "WIS"],
            6,
            "Wizards cast spells of explosive fire, arcing lightning, subtle deception, and spectacular transformations.",
        )
