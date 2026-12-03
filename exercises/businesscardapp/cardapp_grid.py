from datetime import date

from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox

from phonevalidator import PhoneValidator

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
        lyt.addWidget(self.LE_name, 0, 1, 1, 3)

        # .. second row ..
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1, 1, 3)

        # .. third row ..
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1, 1, 3)

        # .. fourth row ..
        LB_zip = QLabel("ZIP Code:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1, 1, 3)

        # .. fifth row ..
        LB_phone = QLabel("Phone Number:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()

        self.LE_phone.setValidator(PhoneValidator(self.LE_phone))
        self.LE_phone.setPlaceholderText("206 555 1234")

        lyt.addWidget(self.LE_phone, 4, 1, 1, 3)

        # .. sixth row ..
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1, 1, 3)

        # .. seventh row ..
        LB_dob = QLabel("DOB (mm/dd/yyyy):")
        lyt.addWidget(LB_dob, 6, 0)

        self.LE_dobmm = QComboBox()
        self.LE_dobmm.addItems([f"{months}" for months in range(1,13)])
        self.LE_dobmm.setPlaceholderText("mm")
        self.LE_dobmm.setCurrentIndex(-1)
        lyt.addWidget(self.LE_dobmm, 6, 1)

        self.LE_dobdd = QComboBox()
        self.LE_dobdd.addItems([f"{days}" for days in range(1,32)])
        self.LE_dobdd.setPlaceholderText("dd")
        self.LE_dobdd.setCurrentIndex(-1)
        lyt.addWidget(self.LE_dobdd, 6, 2)

        self.LE_dobyyyy = QComboBox()
        self.LE_dobyyyy.addItems([f"{years}" for years in range(1960, 2027)])
        self.LE_dobyyyy.setPlaceholderText("yyyy")
        self.LE_dobyyyy.setCurrentIndex(-1)
        lyt.addWidget(self.LE_dobyyyy, 6, 3)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 4, 8, 1) # Row 0, Column 4, 8 tall, 1 wide


        # .. Button at the end (eighth row) ..
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 7, 0, 1, 4)

        PB_print.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.editingFinished.connect(self.on_print_clicked)
        self.LE_city.editingFinished.connect(self.on_print_clicked)
        self.LE_zip.editingFinished.connect(self.on_print_clicked)

        self.LE_email.editingFinished.connect(self.on_print_clicked)
        self.LE_dobdd.currentTextChanged.connect(self.on_print_clicked)
        self.LE_dobmm.currentTextChanged.connect(self.on_print_clicked)
        self.LE_dobyyyy.currentTextChanged.connect(self.on_print_clicked)

        self.LE_phone.editingFinished.connect(self.on_print_clicked)

        phone = self.LE_phone.text()
        # Change only what appears on the card.
        if phone and not self.LE_phone.hasAcceptableInput():
            phone = "Invalid phone number"

    def set_defaults(self):
        pass

    def calculate_age(self):
        # Allow the card to display before a complete DOB is selected.
            if not all((self.year, self.month, self.day)):
                return ""

            # Catch impossible dates
            try:
                birth_date = date(int(self.year), int(self.month), int(self.day))
            except ValueError:
                return "Invalid date"

            today = date.today()

            if birth_date > today:
                return "DOB cannot be in the future"

            has_had_birthday = (
                    (today.month, today.day) >= (birth_date.month, birth_date.day)
            )

            return today.year - birth_date.year - (not has_had_birthday)


    def on_print_clicked(self):
        # print("print button clicked")
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip_code = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        self.month = self.LE_dobmm.currentText()
        self.day = self.LE_dobdd.currentText()
        self.year = self.LE_dobyyyy.currentText()

        card = f"""
Name:    {name}
Address: {address}
City:    {city}, {zip_code}
Phone:   {phone}
Email:   {email}
DOB: {self.month}/{self.day}/{self.year}
Age:     {self.calculate_age()}
"""

        self.viewer.setText(card)