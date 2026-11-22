import sys, math
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QGridLayout,
    QLabel,
    QSpinBox,
    QWidget,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Char2")

        # First step is to get all the stats working with
        # a spin box to control their values. Displaying
        # an automatically updating modifier is bonus

        # Thought I had the logic figured out, but now
        # nothing's showing up at all. Gosh.

        # Next, I want buttons to control the value and a
        # display of the point buy cost. Maybe a disable
        # switch on the increasers if PB is exceeded?

        # Selectors 0-30 defaulting to 10 for each stat
        self.strScore = QSpinBox()
        self.strScore.setValue(10)
        self.strScore.setRange(0, 30)
        self.strScore.valueChanged.connect(self.strChanged)
        self.strMod = 0
        self.strModDisplay = QLabel("+0")

        self.dexScore = QSpinBox()
        self.dexScore.setValue(10)
        self.dexScore.setRange(0, 30)
        self.dexScore.valueChanged.connect(self.dexChanged)
        self.dexMod = 0
        self.dexModDisplay = QLabel("+0")

        self.conScore = QSpinBox()
        self.conScore.setValue(10)
        self.conScore.setRange(0, 30)
        self.conScore.valueChanged.connect(self.conChanged)
        self.conMod = 0
        self.conModDisplay = QLabel("+0")

        self.intScore = QSpinBox()
        self.intScore.setValue(10)
        self.intScore.setRange(0, 30)
        self.intScore.valueChanged.connect(self.intChanged)
        self.intMod = 0
        self.intModDisplay = QLabel("+0")

        self.wisScore = QSpinBox()
        self.wisScore.setValue(10)
        self.wisScore.setRange(0, 30)
        self.wisScore.valueChanged.connect(self.wisChanged)
        self.wisMod = 0
        self.wisModDisplay = QLabel("+0")

        self.chaScore = QSpinBox()
        self.chaScore.setValue(10)
        self.chaScore.setRange(0, 30)
        self.chaScore.valueChanged.connect(self.chaChanged)
        self.chaMod = 0
        self.chaModDisplay = QLabel("+0")

        # Laying out all those stats
        statsLayout = QGridLayout()
        stats = QWidget()
        stats.setLayout(statsLayout)

        statsHeader = QLabel("Choose your stats based on the honor system")
        statsLayout.addWidget(statsHeader, 0, 0, 1, 6)

        statsLayout.addWidget(QLabel("STR"), 1, 0)
        statsLayout.addWidget(self.strScore, 2, 0)
        statsLayout.addWidget(self.strModDisplay, 3, 0)

        statsLayout.addWidget(QLabel("DEX"), 1, 1)
        statsLayout.addWidget(self.dexScore, 2, 1)
        statsLayout.addWidget(self.dexModDisplay, 3, 1)

        statsLayout.addWidget(QLabel("CON"), 1, 2)
        statsLayout.addWidget(self.conScore, 2, 2)
        statsLayout.addWidget(self.conModDisplay, 3, 2)

        statsLayout.addWidget(QLabel("INT"), 1, 3)
        statsLayout.addWidget(self.intScore, 2, 3)
        statsLayout.addWidget(self.intModDisplay, 3, 3)

        statsLayout.addWidget(QLabel("WIS"), 1, 4)
        statsLayout.addWidget(self.wisScore, 2, 4)
        statsLayout.addWidget(self.wisModDisplay, 3, 4)

        statsLayout.addWidget(QLabel("CHA"), 1, 5)
        statsLayout.addWidget(self.chaScore, 2, 5)
        statsLayout.addWidget(self.chaModDisplay, 3, 5)

        self.setCentralWidget(stats)

    # Called whenever a stat changes
    def strChanged(self):
        self.strMod = math.floor((self.strScore.value() - 10) / 2)
        self.strModDisplay.setText(f"{self.strMod:+d}")

    def dexChanged(self):
        self.dexMod = math.ceil((self.dexScore.value() - 10) / 2)
        self.dexModDisplay.setText(f"{self.dexMod:+d}")

    def conChanged(self):
        self.conMod = math.ceil((self.conScore.value() - 10) / 2)
        self.conModDisplay.setText(f"{self.conMod:+d}")

    def intChanged(self):
        self.intMod = math.ceil((self.intScore.value() - 10) / 2)
        self.intModDisplay.setText(f"{self.intMod:+d}")

    def wisChanged(self):
        self.wisMod = math.ceil((self.wisScore.value() - 10) / 2)
        self.wisModDisplay.setText(f"{self.wisMod:+d}")

    def chaChanged(self):
        self.chaMod = math.ceil((self.chaScore.value() - 10) / 2)
        self.chaModDisplay.setText(f"{self.chaMod:+d}")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
