import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
    QSpinBox,
)

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Char2")

# layout = QVBoxLayout()
#
# label = QLabel("Hail, adventurer!")
# layout.addWidget(label)

layout = QGridLayout()

layout.addWidget(QLabel("Strength"), 0, 0)
strengthSpinBox = QSpinBox(), 0, 1
layout.addWidget(strengthSpinBox)

window.setLayout(layout)
window.show()

sys.exit(app.exec())
