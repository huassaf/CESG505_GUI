from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QHBoxLayout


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
        lyt = QHBoxLayout(self) # read available size from self (parent)


        # LB_name = QLabel("Name:", self)
        # LB_name.move(10,10)
        LB_name = QLabel("Name:") #no longer need to add it to parent as we have added it to layout
        lyt.addWidget(LB_name)

        # LE_name = QLineEdit(self)
        # LE_name.move(60,15)
        # LE_name.resize(400,12)
        LE_name = QLineEdit()
        lyt.addWidget(LE_name)

    def set_defaults(self):
        pass