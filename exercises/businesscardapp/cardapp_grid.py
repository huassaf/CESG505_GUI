import email

from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser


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

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # .. second row ..
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # .. third row ..
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # .. fourth row ..
        LB_zip = QLabel("ZIP Code:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # .. fifth row ..
        LB_phone = QLabel("Phone Number:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1)

        # .. sixth row ..
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 6, 1) # Row 0, Column 2, 6 tall, 1 wide


        # .. Button at the end (sixth row) ..
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 6, 0, 1, 2)

        PB_print.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.editingFinished.connect(self.on_print_clicked)
        self.LE_city.editingFinished.connect(self.on_print_clicked)
        self.LE_zip.editingFinished.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)
        self.LE_email.editingFinished.connect(self.on_print_clicked)

    def set_defaults(self):
        pass

    def on_print_clicked(self):
        # print("print button clicked")
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip_code = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()

        card = f"""
Name:    {name}
Address: {address}
City:    {city}, {zip_code}
Phone:   {phone}
Email:   {email}
"""

        self.viewer.setText(card)