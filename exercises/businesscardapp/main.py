import sys
from PyQt6.QtWidgets import QApplication
# from cardapp import CardApp
from cardapp_grid import CardApp

def main():

    app = QApplication(sys.argv)

    w = CardApp()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()