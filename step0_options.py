import sys
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QApplication,
)


class Options(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout()

        self.label = QLabel("Welcome to character creation.")
        self.prompt = QLabel("Adjust the creator settings if you'd like:")
        self.statGen = QComboBox()
        self.statGen.addItem("Standard Array")
        self.statGen.addItem("Point Buy")
        self.statGen.addItem("Rolled")

        layout.addWidget(self.label)
        layout.addWidget(self.prompt)
        layout.addWidget(self.statGen)

        self.setLayout(layout)

    def get_data(self):
        return self.statGen.text()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Options()
    sys.exit(app.exec())
