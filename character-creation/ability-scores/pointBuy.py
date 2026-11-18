import sys, math
from warnings import warn
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import (
    QGridLayout,
    QLabel,
    QSpinBox,
    QWidget,
)


class Stat(QObject):

    # Signals
    scoreChanged = pyqtSignal(int)

    def __init__(self, statName, initialValue: int, rangeMin: int, rangeMax: int):
        self.name = statName
        self.score = QSpinBox()
        self.score.setValue(initialValue)
        self.score.setRange(rangeMin, rangeMax)
        self.score.valueChanged(pointBuy.statChanged)

        @property
        def modifier(self):
            return (self.score.value() - 10) / 2

        print(self.stats[0].modifier)


class pointBuy(QWidget):
    def __init__(self):
        super().__init__()

        self.stats = [
            Stat("Strength", 10, 8, 15),
            Stat("Dexterity", 10, 8, 15),
            Stat("Constitution", 10, 8, 15),
            Stat("Intelligence", 10, 8, 15),
            Stat("Wisdom", 10, 8, 15),
            Stat("Charisma", 10, 8, 15),
        ]
        print(self.stats[0].modifier)

        selector = QWidget()
        selectorLayout = QGridLayout()
        selector.setLayout(selectorLayout)

        selectorHeader = QLabel("Choose your stats based on the Point Buy system")
        selectorLayout.addWidget(selectorHeader, 0, 0, 1, 6)

        selectorLayout.addWidget(QLabel(self.stats[0].name), 1, 0)
        selectorLayout.addWidget(self.stats[0].score, 2, 0)
        selectorLayout.addWidget(self.stats[0].modifier, 3, 0)

        selectorLayout.addWidget(QLabel("DEX"), 1, 1)
        selectorLayout.addWidget(self.dexScore, 2, 1)
        selectorLayout.addWidget(self.dexModDisplay, 3, 1)

        selectorLayout.addWidget(QLabel("CON"), 1, 2)
        selectorLayout.addWidget(self.conScore, 2, 2)
        selectorLayout.addWidget(self.conModDisplay, 3, 2)

        selectorLayout.addWidget(QLabel("INT"), 1, 3)
        selectorLayout.addWidget(self.intScore, 2, 3)
        selectorLayout.addWidget(self.intModDisplay, 3, 3)

        selectorLayout.addWidget(QLabel("WIS"), 1, 4)
        selectorLayout.addWidget(self.wisScore, 2, 4)
        selectorLayout.addWidget(self.wisModDisplay, 3, 4)

        selectorLayout.addWidget(QLabel("CHA"), 1, 5)
        selectorLayout.addWidget(self.chaScore, 2, 5)
        selectorLayout.addWidget(self.chaModDisplay, 3, 5)
