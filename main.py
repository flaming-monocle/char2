import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QStackedWidget,
)

from step0_options import Options
from step1_class import ClassSelect

# from step2_origin import Origin
# from step3_abilityscores import AbilityScores
# from step4_alignment import Alignment
# from step5_details import Details


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Char2")
        self.resize(500, 800)

        main_layout = QVBoxLayout()

        self.stack = QStackedWidget()

        self.step0 = Options()
        self.step1 = ClassSelect()
        # self.step2 = Origin()
        # self.step3 = AbilityScores()
        # self.step4 = Alignment()
        # self.step5 = Details()

        self.stack.addWidget(self.step0)
        self.stack.addWidget(self.step1)
        # self.stack.addWidget(self.step2)
        # self.stack.addWidget(self.step3)
        # self.stack.addWidget(self.step4)
        # self.stack.addWidget(self.step5)

        main_layout.addWidget(self.stack)

        nav_layout = QHBoxLayout()
        self.btn_prev = QPushButton("Previous")
        self.btn_next = QPushButton("Next")

        self.btn_prev.clicked.connect(self.go_previous)
        self.btn_next.clicked.connect(self.go_next)

        nav_layout.addWidget(self.btn_prev)
        nav_layout.addWidget(self.btn_next)

        main_layout.addLayout(nav_layout)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        self.update_nav_state()

    def go_next(self):
        current_index = self.stack.currentIndex()
        if current_index < self.stack.count() - 1:
            self.stack.setCurrentIndex(current_index + 1)
            self.update_nav_state()

    def go_previous(self):
        current_index = self.stack.currentIndex()
        if current_index > 0:
            self.stack.setCurrentIndex(current_index - 1)
            self.update_nav_state()

    def update_nav_state(self):
        current_index = self.stack.currentIndex()
        self.btn_prev.setEnabled(current_index > 0)
        self.btn_next.setEnabled(current_index < self.stack.count() - 1)

        if current_index == self.stack.count() - 1:
            self.btn_next.setEnabled(self.check_finished())

            self.btn_next.setText("Finish")
        else:
            self.btn_next.setText("Next")

    def check_finished(self):
        if self.step1.selClass == "":
            return False
        # elif self.step2.selOrigin == "":
        #     return False
        # elif self.step3.statsValid == False:
        #     return False
        else:
            return True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
