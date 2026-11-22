from PyQt6.Qtcore import QObject, pyqtSignal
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


class ClassesFramework(QObject):

    # Signals
    classChanged = pyqtSignal()

    def __init__(self, className: str, classBlurb: str, classSaves, classDetails: str):
        self.name = className
        self.blurb = classBlurb
        self.saves = "Saves:" + classSaves[0] + ", " + classSaves[1]
        self.details = classDetails


class Class(QWidget):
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

        self.artiButton = QRadioButton("Artificer")
        self.artiButton.clicked.connect(self.classChanged(Classes.Artificer))

        self.barbButton = QRadioButton("Barbarian")
        self.barbButton.clicked.connect(self.classchanged())

        self.bardButton = QRadioButton("Bard")
        self.bardButton.clicked.connect(self.classchanged())

        self.clerButton = QRadioButton("Cleric")
        self.clerButton.clicked.connect(self.classchanged())

        self.druiButton = QRadioButton("Druid")
        self.druiButton.clicked.connect(self.classchanged())

        self.fighButton = QRadioButton("Fighter")
        self.fighButton.clicked.connect(self.classchanged())

        self.monkButton = QRadioButton("Monk")
        self.monkButton.clicked.connect(self.classchanged())

        self.palaButton = QRadioButton("Paladin")
        self.palaButton.clicked.connect(self.classchanged())

        self.rangButton = QRadioButton("Ranger")
        self.rangButton.clicked.connect(self.classchanged())

        self.roguButton = QRadioButton("Rogue")
        self.roguButton.clicked.connect(self.classchanged())

        self.sorcButton = QRadioButton("Sorcerer")
        self.sorcButton.clicked.connect(self.classchanged())

        self.warlButton = QRadioButton("Warlock")
        self.warlButton.clicked.connect(self.classchanged())

        self.wizaButton = QRadioButton("Wizard")
        self.wizaButton.clicked.connect(self.classchanged())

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

        descBoxLayout = QVBoxLayout()
        descBox = QGroupBox("Class Details")
        descBox.setLayout(descBoxLayout)

        descBoxLayout.addWidget()

        ioWindowLayout.addWidget(descBox, 0, 1)

        layout.addWidget(ioWindowLayout)

        self.setLayout(layout)

        def get_data(self):
            return self.classChoice.text()
