import sys
from PyQt6.QtWidgets import QApplication, QWidget
from cardapp import CardApp

def main():

    app = QApplication(sys.argv)

    w = CardApp()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()