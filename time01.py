import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QDateTimeEdit, QPushButton


class TimeDateEditDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Time and Date Edit Demo")
        self.setGeometry(100, 100, 400, 200)

        layout = QVBoxLayout()

        self.datetime_edit = QDateTimeEdit(self)
        self.datetime_edit.setDateTime(self.datetime_edit.dateTime().currentDateTime())  # Set current date and time

        layout.addWidget(self.datetime_edit)

        button = QPushButton("Get Date and Time", self)
        button.clicked.connect(self.get_date_time)
        layout.addWidget(button)

        self.setLayout(layout)

    def get_date_time(self):
        datetime = self.datetime_edit.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        print("Selected Date and Time:", datetime)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TimeDateEditDemo()
    window.show()
    sys.exit(app.exec_())
