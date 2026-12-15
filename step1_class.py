import sys
from warnings import warn
from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import (
    QWidget,
    QFrame,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QRadioButton,
    QButtonGroup,
    QGroupBox,
    QApplication,
)


class ClassSelect(QWidget):
    def __init__(self) -> None:
        super().__init__()
        # VBox containing everything, starting with a full-width header.
        layout = QVBoxLayout()

        self.subHeader = QLabel(
            """
            Your class is the greatest determinant of how you play the game. 
            It defines your role in the party, your strengths and weaknesses, and greatly impacts roleplay.
            Speak with your DM and the rest of your party about this choice to ensure a cohesive team. 
            """
        )
        self.subHeader.wordWrap()

        layout.addWidget(self.subHeader)

        # Now some definitions for later
        self.selClass = QObject()

        self.selClassName = QLabel("")
        self.selClassName.setWordWrap(True)
        self.selClassName.setLineWidth(1)
        self.selClassBlurb = QLabel("")
        self.selClassBlurb.setWordWrap(True)
        self.selClassBlurb.setLineWidth(1)
        self.selClassMainStat = QLabel("")
        self.selClassMainStat.setWordWrap(True)
        self.selClassMainStat.setLineWidth(1)
        self.selClassSaves = QLabel("")
        self.selClassSaves.setWordWrap(True)
        self.selClassSaves.setLineWidth(1)
        self.selClassHitdie = QLabel("")
        self.selClassHitdie.setWordWrap(True)
        self.selClassHitdie.setLineWidth(1)
        self.selClassHitdieTT = QLabel("")
        self.selClassHitdieTT.setWordWrap(True)
        self.selClassHitdieTT.setLineWidth(1)

        self.artiObject = QObject()
        self.artiObject.name = "Artificer"
        self.artiObject.tooltip = "A Magical Crafter and Inventor of Wonders"
        self.artiObject.mainStat = "Intelligence"
        self.artiObject.saves = ["INT", "CON"]
        self.artiObject.hitDie = 8
        self.artiObject.details = "Artificers use ingenuity and magic to unlock extraordinary capabilities in objects."

        self.barbObject = QObject()
        self.barbObject.name = "Barbarian"
        self.barbObject.tooltip = "A Fierce Warrior of Primal Rage"
        self.barbObject.mainStat = "Strength"
        self.barbObject.saves = ["STR", "CON"]
        self.barbObject.hitDie = 12
        self.barbObject.details = "Barbarians are mighty warriors who are powered by primal forces of the multiverse that manifest as a Rage."

        self.bardObject = QObject()
        self.bardObject.name = "Bard"
        self.bardObject.tooltip = "An Inspiring Performer of Music, Dance, and Magic"
        self.bardObject.mainStat = "Charisma"
        self.bardObject.saves = ["DEX", "CHA"]
        self.bardObject.hitDie = 8
        self.bardObject.details = "Bards are experts art inspiring others, soothing hurts, disheartening foes, and creating illusions"

        self.clerObject = QObject()
        self.clerObject.name = "Cleric"
        self.clerObject.tooltip = "A Miraculous Priest of Divine Power"
        self.clerObject.mainStat = "Wisdom"
        self.clerObject.saves = ["WIS", "CHA"]
        self.clerObject.hitDie = 8
        self.clerObject.details = "Clerics can reach out to the divine magic of the Outer Planes and channel it to bolster people and battle foes."

        self.druiObject = QObject()
        self.druiObject.name = "Druid"
        self.druiObject.tooltip = "A Nature Priest of Primal Power"
        self.druiObject.mainStat = "Wisdom"
        self.druiObject.saves = ["INT", "WIS"]
        self.druiObject.hitDie = 8
        self.druiObject.details = "Druids call on the forces of nature, harnessing magic ot heal, transform int oanimals, and wield elemental destruction."

        self.fighObject = QObject()
        self.fighObject.name = "Fighter"
        self.fighObject.tooltip = "A Master of All Arms and Armor"
        self.fighObject.mainStat = "Strength or Dexterity"
        self.fighObject.saves = ["STR", "CON"]
        self.fighObject.hitDie = 10
        self.fighObject.details = "Fighters all share an unparalleled prowess with weapons and armor, and are well acquainted with death - both meting it out and defying it."

        self.monkObject = QObject()
        self.monkObject.name = "Monk"
        self.monkObject.tooltip = "A Martial Artist of Supernatural Focus"
        self.monkObject.mainStat = "Dexterity & Wisdom"
        self.monkObject.saves = ["STR", "DEX"]
        self.monkObject.hitDie = 8
        self.monkObject.details = "Monks focus their internal reservoirs of power to create extraordinary, even supernatural, effects."

        self.palaObject = QObject()
        self.palaObject.name = "Paladin"
        self.palaObject.tooltip = "A devout Warrior of Sacred Oaths"
        self.palaObject.mainStat = "Strength & Charisma"
        self.palaObject.saves = ["WIS", "CHA"]
        self.palaObject.hitDie = 10
        self.palaObject.details = "Paladins live on the front lines of the cosmic struggle, united by their oaths against the forces of annihilation."

        self.rangObject = QObject()
        self.rangObject.name = "Ranger"
        self.rangObject.tooltip = "A Wandering Warrior Imbued with Primal Power"
        self.rangObject.mainStat = "Dexterity & Wisdom"
        self.rangObject.saves = ["STR", "DEX"]
        self.rangObject.hitDie = 10
        self.rangObject.details = "Rangers are honed with deadly focus and harness primal powers to protect the world from the ravages of monsters and tyrants."

        self.roguObject = QObject()
        self.roguObject.name = "Rogue"
        self.roguObject.tooltip = "A Dexterous Expert in Stealth and Subterfuge"
        self.roguObject.mainStat = "Dexterity"
        self.roguObject.saves = ["DEX", "INT"]
        self.roguObject.hitDie = 8
        self.roguObject.details = "Rogues have a knack for finding the solution to just about any problem, prioritizing subtle strikes over brute strength."

        self.sorcObject = QObject()
        self.sorcObject.name = "Sorcerer"
        self.sorcObject.tooltip = "A Dazzling Mage filled with Innate Magic"
        self.sorcObject.mainStat = "Charisma"
        self.sorcObject.saves = ["CON", "CHA"]
        self.sorcObject.hitDie = 6
        self.sorcObject.details = "Sorcerers harness and channel the raw, roiling power of innate magic that is stamped into their very being."

        self.warlObject = QObject()
        self.warlObject.name = "Warlock"
        self.warlObject.tooltip = "An Occultist Empowered by Otherworldly Pacts"
        self.warlObject.mainStat = "Charisma"
        self.warlObject.saves = ["WIS", "CHA"]
        self.warlObject.hitDie = 8
        self.warlObject.details = "Warlocks quest for knowledge that lies hidden in the fabric of the multiverse, piecing together arcane secrets to bolster their own power."

        self.wizaObject = QObject()
        self.wizaObject.name = "Wizard"
        self.wizaObject.tooltip = "A Scholarly Magic-User of Arcane Power"
        self.wizaObject.mainStat = "Intelligence"
        self.wizaObject.saves = ["INT", "WIS"]
        self.wizaObject.hitDie = 6
        self.wizaObject.details = "Wizards cast spells of explosive fire, arcing lightning, subtle deception, and spectacular transformations."

        # Back to logic for the IO box: buttons left, info right
        ioWindow = QHBoxLayout()

        # A nice outline for the class select buttons
        classBoxFrame = QGroupBox("Select Class")
        classBoxFrame.setMinimumWidth(180)
        classBoxFrame.setMaximumWidth(200)
        classBox = QVBoxLayout()  # The buttons themselves

        self.artiButton = QRadioButton("Artificer", self)
        self.barbButton = QRadioButton("Barbarian", self)
        self.bardButton = QRadioButton("Bard", self)
        self.clerButton = QRadioButton("Cleric", self)
        self.druiButton = QRadioButton("Druid", self)
        self.fighButton = QRadioButton("Fighter", self)
        self.monkButton = QRadioButton("Monk", self)
        self.palaButton = QRadioButton("Paladin", self)
        self.rangButton = QRadioButton("Ranger", self)
        self.roguButton = QRadioButton("Rogue", self)
        self.sorcButton = QRadioButton("Sorcerer", self)
        self.warlButton = QRadioButton("Warlock", self)
        self.wizaButton = QRadioButton("Wizard", self)

        self.classButtons = QButtonGroup()
        self.classButtons.addButton(self.artiButton)
        self.classButtons.addButton(self.barbButton)
        self.classButtons.addButton(self.bardButton)
        self.classButtons.addButton(self.clerButton)
        self.classButtons.addButton(self.druiButton)
        self.classButtons.addButton(self.fighButton)
        self.classButtons.addButton(self.monkButton)
        self.classButtons.addButton(self.palaButton)
        self.classButtons.addButton(self.rangButton)
        self.classButtons.addButton(self.roguButton)
        self.classButtons.addButton(self.sorcButton)
        self.classButtons.addButton(self.warlButton)
        self.classButtons.addButton(self.wizaButton)

        classBox.addWidget(self.artiButton)
        classBox.addWidget(self.barbButton)
        classBox.addWidget(self.bardButton)
        classBox.addWidget(self.clerButton)
        classBox.addWidget(self.druiButton)
        classBox.addWidget(self.fighButton)
        classBox.addWidget(self.monkButton)
        classBox.addWidget(self.palaButton)
        classBox.addWidget(self.rangButton)
        classBox.addWidget(self.roguButton)
        classBox.addWidget(self.sorcButton)
        classBox.addWidget(self.warlButton)
        classBox.addWidget(self.wizaButton)

        classBoxFrame.setLayout(classBox)

        ioWindow.addWidget(classBoxFrame)

        # Right side of the viewport, automatically populated based on class selection
        descBox = QVBoxLayout()

        descBox.addWidget(self.selClassName)
        descBox.addWidget(self.selClassBlurb)
        descBox.addWidget(self.selClassMainStat)
        descBox.addWidget(self.selClassSaves)
        descBox.addWidget(self.selClassHitdie)

        self.artiButton.toggled.connect(lambda: self.classChanged(self.artiObject))
        self.barbButton.toggled.connect(lambda: self.classChanged(self.barbObject))
        self.bardButton.toggled.connect(lambda: self.classChanged(self.bardObject))
        self.clerButton.toggled.connect(lambda: self.classChanged(self.clerObject))
        self.druiButton.toggled.connect(lambda: self.classChanged(self.druiObject))
        self.fighButton.toggled.connect(lambda: self.classChanged(self.fighObject))
        self.monkButton.toggled.connect(lambda: self.classChanged(self.monkObject))
        self.palaButton.toggled.connect(lambda: self.classChanged(self.palaObject))
        self.rangButton.toggled.connect(lambda: self.classChanged(self.rangObject))
        self.roguButton.toggled.connect(lambda: self.classChanged(self.roguObject))
        self.sorcButton.toggled.connect(lambda: self.classChanged(self.sorcObject))
        self.warlButton.toggled.connect(lambda: self.classChanged(self.warlObject))
        self.wizaButton.toggled.connect(lambda: self.classChanged(self.wizaObject))

        ioWindow.addLayout(descBox)

        layout.addLayout(ioWindow)
        self.setLayout(layout)

    def classChanged(self, classObj):
        self.selClassName.setText("<b>" + classObj.name)
        self.selClassBlurb.setText("<i>" + classObj.tooltip)
        self.selClassMainStat.setText("Main stat: " + classObj.mainStat)
        self.selClassSaves.setText(
            "Saves: " + classObj.saves[0] + ", " + classObj.saves[1]
        )
        self.selClassHitdie.setText("Hit Die: d" + str(classObj.hitDie))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ClassSelect()
    sys.exit(app.exec())
