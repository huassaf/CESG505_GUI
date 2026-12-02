from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton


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
        lyt = QGridLayout(self) # read available size from self (parent)

        # .. first row ..
        LB_name = QLabel("Name:") #no longer need to add it to parent as we have added it to layout
        lyt.addWidget(LB_name, 0, 0)

        LE_name = QLineEdit()
        lyt.addWidget(LE_name, 0, 1)

        # .. second row ..
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        LE_address = QLineEdit()
        lyt.addWidget(LE_address, 1, 1)

        # .. third row ..
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        LE_city = QLineEdit()
        lyt.addWidget(LE_city, 2, 1)

        # .. fourth row ..
        LB_zip = QLabel("ZIP Code:")
        lyt.addWidget(LB_zip, 3, 0)

        LE_zip = QLineEdit()
        lyt.addWidget(LE_zip, 3, 1)

        # .. fifth row ..
        LB_phone = QLabel("Phone Number:")
        lyt.addWidget(LB_phone, 4, 0)

        LE_phone = QLineEdit()
        lyt.addWidget(LE_phone, 4, 1)

        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 5, 0, 1, 2)


    def set_defaults(self):
        pass