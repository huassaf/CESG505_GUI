from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit


class CardApp(QFrame):
    def __init__(self):
        super().__init__()
        self.initUI()

        self.set_defaults()

        self.show()

    def initUI(self):
        self.resize(500, 200)
        self.move(300, 200)
        self.setWindowTitle("Business Card Application")

        # add objects
        LB_name = QLabel("Name:", self)
        LB_name.move(10,10)

        LE_name = QLineEdit(self)
        LE_name.move(60,15)
        LE_name.resize(400,12)

    def set_defaults(self):
        pass