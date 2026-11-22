from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import (
    QWidget,
    QGridLayout,
    QVBoxLayout,
    QLabel,
    QRadioButton,
    QButtonGroup,
    QGroupBox,
)
from classes import Classes


class ClassBuild(QObject):
    def __init__(self, name, tooltip, mainStat, saves, hitDie, details):
        self.name = name
        self.tooltip = tooltip
        self.mainStat = mainStat
        self.save1 = saves[0]
        self.save2 = saves[1]
        self.hitDie = hitDie
        self.details = details


class ClassSelect(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout()

        self.header = QLabel("Step 1: Select your class.")
        self.lineBreak = QLabel("")
        self.label = QLabel(
            """
            Your class is the greatest determinant of how you play the game. 
            It defines your role in the party, your strengths and weaknesses, and greatly impacts roleplay.
            Speak with your DM and the rest of your party about this choice to ensure a cohesive team. 
            """
        )

        layout.addWidget(self.header)
        layout.addWidget(self.lineBreak)
        layout.addWidget(self.label)
        layout.addWidget(self.lineBreak)

        ioWindowLayout = QGridLayout()
        ioWindow = QWidget()
        ioWindow.setLayout(ioWindowLayout)

        classBoxLayout = QVBoxLayout()
        classBox = QGroupBox("Select Class")
        classBox.setLayout(classBoxLayout)

        self.selClass = QObject()

        self.artiButton = QRadioButton("Artificer")
        self.barbButton = QRadioButton("Barbarian")
        self.bardButton = QRadioButton("Bard")
        self.clerButton = QRadioButton("Cleric")
        self.druiButton = QRadioButton("Druid")
        self.fighButton = QRadioButton("Fighter")
        self.monkButton = QRadioButton("Monk")
        self.rangButton = QRadioButton("Ranger")
        self.roguButton = QRadioButton("Rogue")
        self.sorcButton = QRadioButton("Sorcerer")
        self.warlButton = QRadioButton("Warlock")
        self.wizaButton = QRadioButton("Wizard")

        self.artiObject = Classes.Artificer
        self.barbObject = Classes.Barbarian
        self.bardObject = Classes.Bard
        self.clerObject = Classes.Cleric
        self.druiObject = Classes.Druid
        self.fighObject = Classes.Fighter
        self.monkObject = Classes.Monk
        self.rangObject = Classes.Ranger
        self.roguObject = Classes.Rogue
        self.sorcObject = Classes.Sorcerer
        self.warlObject = Classes.Warlock
        self.wizaObject = Classes.Wizard

        self.artiButton.clicked.connect(
            self.classInfo(
                "Artificer",
                "A Magical Crafter and Inventor of Wonders",
                "Intelligence",
                ["INT, CON"],
                8,
                "Artificers use ingenuity and magic to unlock extraordinary capabilities in objects.",
            )
        )
        self.artiButton.clicked.connect(
            self.classChanged(self.artiObject)
        )
        self.barbButton.clicked.connect(
            self.classChanged(self.barbObject)
        )
        self.bardButton.clicked.connect(self.classChanged(self.bardObject))
        self.clerButton.clicked.connect(self.classChanged(self.clerObject))
        self.druiButton.clicked.connect(self.classChanged(self.druiObject))
        self.fighButton.clicked.connect(self.classChanged(self.fighObject))
        self.monkButton.clicked.connect(self.classChanged(self.monkObject))
        self.palaButton.clicked.connect(self.classChanged(self.rangObject))
        self.rangButton.clicked.connect(self.classChanged(self.roguObject))
        self.roguButton.clicked.connect(self.classChanged(self.sorcObject))
        self.sorcButton.clicked.connect(self.classChanged(self.warlObject))
        self.wizaButton.clicked.connect(self.classChanged(self.wizaObject))

        self.classesGroup = QButtonGroup(self)
        self.classesGroup.addButton(self.artiButton)
        self.classesGroup.addButton(self.barbButton)
        self.classesGroup.addButton(self.bardButton)
        self.classesGroup.addButton(self.clerButton)
        self.classesGroup.addButton(self.druiButton)
        self.classesGroup.addButton(self.fighButton)
        self.classesGroup.addButton(self.monkButton)
        self.classesGroup.addButton(self.palaButton)
        self.classesGroup.addButton(self.rangButton)
        self.classesGroup.addButton(self.roguButton)
        self.classesGroup.addButton(self.sorcButton)
        self.classesGroup.addButton(self.warlButton)
        self.classesGroup.addButton(self.wizaButton)

        classBoxLayout.addWidget(self.artiButton)
        classBoxLayout.addWidget(self.barbButton)
        classBoxLayout.addWidget(self.bardButton)
        classBoxLayout.addWidget(self.clerButton)
        classBoxLayout.addWidget(self.druiButton)
        classBoxLayout.addWidget(self.fighButton)
        classBoxLayout.addWidget(self.monkButton)
        classBoxLayout.addWidget(self.palaButton)
        classBoxLayout.addWidget(self.rangButton)
        classBoxLayout.addWidget(self.roguButton)
        classBoxLayout.addWidget(self.sorcButton)
        classBoxLayout.addWidget(self.warlButton)
        classBoxLayout.addWidget(self.wizaButton)

        ioWindowLayout.addWidget(classBox, 0, 0)

        # Right side of the viewport, automatically
        # populated based on class selection
        descBoxLayout = QVBoxLayout()
        descBox = QGroupBox("Class Details")
        descBox.setLayout(descBoxLayout)

        self.selNone = (
            "Select a class to see details about it here before confirming below."
        )

        self.selClass = ""

        descBoxLayout.addWidget(self.selTitle)
        descBoxLayout.addWidget(self.selTooltip)
        descBoxLayout.addWidget(self.selSaves)
        descBoxLayout.addWidget(self.selSavesTT)
        descBoxLayout.addWidget(self.selHitdie)
        descBoxLayout.addWidget(self.selHitdieTT)

        ioWindowLayout.addWidget(descBox, 0, 1)

        layout.addWidget(ioWindowLayout)

        self.setLayout(layout)

    def classInfo(self, name, tooltip, mainStat, saves, hitdie, details):

    def classChanged(self, classChoice):
        # Rebuild display widgets to match new class:
        self.anyChecked = False

        for button in self.classesGroup:
            if button.isChecked():

                self.selClass = classChoice
                self.anyChecked = True
                self.selTitle = self.selClass.title
                self.selTooltip = (
                    self.selClass.tooltip
                    + "; an individual of extraordinary "
                    + self.selClass.mainStat
                )
                self.selSaves = (
                    "Saves: " + self.selClass.save1 + ", " + self.selClass.save2
                )
                self.selSavesTT = '  - Your class\'s Saving Throw Proficiencies, or "Saves", bolster your defenses against different types of challenges.'
                self.selHitdie = "Hit Die: d" + str(self.selClass.hitDie)
                self.selHitdieTT = "The larger your *hit die*, the more damage you can take before you're overcome, and how quickly you heal. Ranges from d6 (squishy) to d12 (sturdy)."
                break

        if self.anyChecked == False:
            self.selClass = ""
            self.selTitle = self.selNone
            self.selTooltip = ""
            self.selSaves = ""
            self.selSavesTT = ""
            self.selHitdie = ""
            self.selHitdieTT = ""

    def get_data(self):
        return self.selClass
