import sys, math
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QGridLayout,
    QLabel,
    QSpinBox,
    QWidget,
    QPushButton,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Char2")
        self.setGeometry(500, 500, 500, 500)

        # Selectors 8-16 defaulting to 10 for each stat
        # self.strScore = QSpinBox()
        # self.strScore.setValue(10)
        # self.strScore.setRange(8, 16)
        # self.strScore.valueChanged.connect(self.statChanged)
        # self.strMod = 0
        # self.strModDisplay = QLabel("+0")

        # self.dexScore = QSpinBox()
        # self.dexScore.setValue(10)
        # self.dexScore.setRange(8, 16)
        # self.dexScore.valueChanged.connect(self.statChanged)
        # self.dexMod = 0
        # self.dexModDisplay = QLabel("+0")

        # self.conScore = QSpinBox()
        # self.conScore.setValue(10)
        # self.conScore.setRange(8, 16)
        # self.conScore.valueChanged.connect(self.statChanged)
        # self.conMod = 0
        # self.conModDisplay = QLabel("+0")

        # self.intScore = QSpinBox()
        # self.intScore.setValue(10)
        # self.intScore.setRange(8, 16)
        # self.intScore.valueChanged.connect(self.statChanged)
        # self.intMod = 0
        # self.intModDisplay = QLabel("+0")

        # self.wisScore = QSpinBox()
        # self.wisScore.setValue(10)
        # self.wisScore.setRange(8, 16)
        # self.wisScore.valueChanged.connect(self.statChanged)
        # self.wisMod = 0
        # self.wisModDisplay = QLabel("+0")

        # self.chaScore = QSpinBox()
        # self.chaScore.setValue(10)
        # self.chaScore.setRange(8, 16)
        # self.chaScore.valueChanged.connect(self.statChanged)
        # self.chaMod = 0
        # self.chaModDisplay = QLabel("+0")

        # Laying out all those stats
        stats = QWidget()
        statsLayout = QGridLayout()
        stats.setLayout(statsLayout)

        statsHeader = QLabel("Choose your stats based on the Point Buy system")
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

        # Point buy system and stats
        pointBuy = QWidget()
        pointBuyLayout = QGridLayout()
        pointBuy.setLayout(pointBuyLayout)

        pointBuyHeader = QLabel(
            """The Point Buy system explained:
                - All stats begin at 10, with a +0 modifier to rolls
                - Choose which stats to increase or decrease. Increasing stats costs points.
                - Your points budget begins at 15.
                - Stats cannot be reduced below 8, or increased above 15.
                - Increasing a stat to 14 or 15 costs 2 points, all other increments cost 1.
                - Other choices may add to these stats, like background or magic items."""
        )
        pointBuyLayout.addWidget(pointBuyHeader, 0, 0, 1, 2)

        self.pointBudget = 27
        self.pointBudgetDisplay = QLabel("+15")
        pointBuyLayout.addWidget(QLabel("Your remaining points budget is:"), 1, 0)
        pointBuyLayout.addWidget(self.pointBudgetDisplay, 1, 1)

        # prevNextPage = QWidget()
        # prevNextPageLayout = QGridLayout()
        # prevNextPage.setLayout(prevNextPageLayout)

        # self.budgetSpent = False
        # self.budgetStatus = "Spend all points without going over to proceed."

        # self.nextButton = QPushButton("Next: Appearance & Personality")
        # self.prevButton = QPushButton("Previous: ")
        # # TODO enable "next" only when self.budgetSpent == True
        # prevNextPageLayout.addWidget(QLabel(self.budgetStatus) 0, 0, 1, 2)
        # prevNextPageLayout.addWidget(self.nextButton)
        # prevNextPageLayout.addWidget(self.prevButton)

        statPickerLayout = QGridLayout()
        statPicker = QWidget()
        statPicker.setLayout(statPickerLayout)

        statPickerLayout.addWidget(stats, 0, 0)
        statPickerLayout.addWidget(pointBuy, 1, 0)
        # statPickerLayout.addWidget(prevNextPage, 2, 0)

        self.setCentralWidget(statPicker)

    # def nextButtonClicked(self):
    #     self.setCentralWidget()
    # def prevButtonClicked(self):
    #     self.setCentralWidget(statMethod)

    # Called whenever a stat changes
    def statChanged(self):
        self.strCost = self.strScore.value() - 8
        if self.strScore.value() >= 14:
            self.strCost += self.strScore.value() - 13

        self.dexCost = self.dexScore.value() - 8
        if self.dexScore.value() >= 14:
            self.dexCost += self.dexScore.value() - 13

        self.conCost = self.conScore.value() - 8
        if self.conScore.value() >= 14:
            self.conCost += self.conScore.value() - 13

        self.intCost = self.intScore.value() - 8
        if self.intScore.value() >= 14:
            self.intCost += self.intScore.value() - 13

        if self.wisScore.value() >= 14:
            self.wisCost += self.wisScore.value() - 13
        self.wisCost = self.wisScore.value() - 8

        self.chaCost = self.chaScore.value() - 8
        if self.chaScore.value() >= 14:
            self.chaCost += self.chaScore.value() - 13

        self.pointBudget = 27 - (
            self.strCost
            + self.dexCost
            + self.conCost
            + self.intCost
            + self.wisCost
            + self.chaCost
        )
        self.pointBudgetDisplay.setText(f"{self.pointBudget:+d}")

        if self.pointBudget == 0:
            self.budgetSpent = True
            self.budgetStatus = "Stats allocated. Proceed when ready:"
        elif self.pointBudget > 0:
            self.budgetSpent = False
            self.budgetStatus = "Spend all points to proceed."
        elif self.pointBudget < 0:
            self.budgetSpent = False
            self.budgetStatus = "Reduce overspending to proceed."

        self.strMod = math.floor((self.strScore.value() - 10) / 2)
        self.strModDisplay.setText(f"{self.strMod:+d}")

        self.dexMod = math.ceil((self.dexScore.value() - 10) / 2)
        self.dexModDisplay.setText(f"{self.dexMod:+d}")

        self.conMod = math.ceil((self.conScore.value() - 10) / 2)
        self.conModDisplay.setText(f"{self.conMod:+d}")

        self.intMod = math.ceil((self.intScore.value() - 10) / 2)
        self.intModDisplay.setText(f"{self.intMod:+d}")

        self.wisMod = math.ceil((self.wisScore.value() - 10) / 2)
        self.wisModDisplay.setText(f"{self.wisMod:+d}")

        self.chaMod = math.ceil((self.chaScore.value() - 10) / 2)
        self.chaModDisplay.setText(f"{self.chaMod:+d}")


#   def onChange(self):
#       self.strMod = math.floor((self.strScore.value() - 10) / 2)
#       self.strModDisplay.setText(f"{self.strMod:+d}")

#       self.dexMod = math.ceil((self.dexScore.value() - 10) / 2)
#       self.dexModDisplay.setText(f"{self.dexMod:+d}")

#       self.conMod = math.ceil((self.conScore.value() - 10) / 2)
#       self.conModDisplay.setText(f"{self.conMod:+d}")

#       self.intMod = math.ceil((self.intScore.value() - 10) / 2)
#       self.intModDisplay.setText(f"{self.intMod:+d}")

#       self.wisMod = math.ceil((self.wisScore.value() - 10) / 2)
#       self.wisModDisplay.setText(f"{self.wisMod:+d}")

#       self.chaMod = math.ceil((self.chaScore.value() - 10) / 2)
#       self.chaModDisplay.setText(f"{self.chaMod:+d}")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
