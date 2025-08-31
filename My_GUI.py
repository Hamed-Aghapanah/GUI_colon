from PyQt5 import QtWidgets, uic
import sys
from PyQt5.QtWidgets import QMainWindow

class MyClass(QtWidgets, QMainWindow):
    def __init__(self):
        super(MyClass, self).__init__()
        uic.loadUi('', self)
        self.show()

app = QtWidgets.QApplication(sys.argv)
myWindow = MyClass()
sys.exit(app.exec_())
