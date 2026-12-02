from PyQt6.QtWidgets import QFrame

class CardApp(QFrame):
    def __init__(self):
        super().__init__()
        self.initUI()

        self.set_defaults()


    def initUI(self):
        self.resize(500, 200)
        self.move(300, 200)
        self.setWindowTitle("Business Card Application")
        self.show()

    def set_defaults(self):
        pass