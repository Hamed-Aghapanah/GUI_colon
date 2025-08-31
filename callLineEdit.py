import sys
from PyQt5.QtCore import pyqtSlot
from demoLineEdit import Ui_Dialog
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QFileDialog, QGraphicsView, QGraphicsScene, QVBoxLayout, QWidget, QGraphicsPixmapItem
from PyQt5.QtGui import QPixmap, QImage, QColor, qRgb
from PyQt5.QtCore import Qt, QRect
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QDateTimeEdit, QPushButton


import cv2
import numpy as np


class MyMainWindow(QMainWindow):
    def __init__(self):
        super(MyMainWindow, self).__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # Connect the button's clicked signal to the slot function
        self.ui.pushButton_Load_Image.clicked.connect(self.load_image)
        self.ui.pushButton_preview_HSV.clicked.connect(self.preview_hsv)

        self.ui.dateTimeEdit.setDateTime(
            self.ui.dateTimeEdit.dateTime().currentDateTime())
        self.ui.dateTimeEdit.dateTimeChanged.connect(self.print_date_time)

    def print_date_time(self, datetime):
        formatted_datetime = datetime.toString("yyyy-MM-dd hh:mm:ss")
        print("Selected Date and Time:", formatted_datetime)

    def load_image(self):
        # Open a file dialog to select an image
        file_dialog = QtWidgets.QFileDialog()
        filename, _ = file_dialog.getOpenFileName(
            self, 'Open Image', '', 'Image Files (*.png *.jpg *.bmp)')
        if filename:
            # Load the image
            pixmap = QtGui.QPixmap(filename)
            self.image = cv2.imread (filename)
            print('self.image 0',np.shape(self.image))

            # Resize the image to fit into the graphics view
            pixmap = pixmap.scaled(
                self.ui.graphicsView_Load_Image.size(), QtCore.Qt.KeepAspectRatio)
            print('pixmap 0',np.shape(pixmap))
            # Create a scene and add the pixmap to it
            scene = QtWidgets.QGraphicsScene(self)
            scene.addPixmap(pixmap)

            # Set the scene in the graphics view
            self.ui.graphicsView_Load_Image.setScene(scene)

    def preview_hsv(self):
        print('hhhhhhhhhhhhhh')
        # scene = self.ui.graphicsView_Load_Image.scene()
        # if scene is None:
        #     return
        print('np.shape(self.image)', np.shape(self.image))
        channel = self.ui.comboBox_hsv.currentText()
        print('channel', channel)
        # pixmap_item = scene.items()[0]
        # image = pixmap_item.pixmap().toImage()
        # img = np.array(self.image.convertToFormat(QImage.Format_RGB888))
        hsv = cv2.cvtColor(self.image, cv2.COLOR_RGB2HSV)
        print('np.shape(hsv)', np.shape(hsv))
        print(1)
        if 'H' in channel:
            channel_img = hsv[:, :, 0]
        elif 'S-' in channel:
            channel_img = hsv[:, :, 1]
        elif 'V-' in channel:
            channel_img = hsv[:, :, 2]
        else:
            return

        channel_img = cv2.cvtColor(channel_img, cv2.COLOR_GRAY2RGB)
        h, w, ch = channel_img.shape
        bytesPerLine = ch * w
        qImg = QImage(channel_img.data, w, h,
                      bytesPerLine, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qImg)
        self.ui.graphicsView_filter.setScene(self._create_scene(pixmap))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    dialog = MyMainWindow()
    dialog.show()
    sys.exit(app.exec_())
