import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QFileDialog, QGraphicsView, QGraphicsScene, QVBoxLayout, QWidget
from PyQt5.QtGui import QPixmap, QImage, QColor, qRgb
from PyQt5.QtCore import Qt, QRect

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        self.setWindowTitle("Image Processing App")
        self.setGeometry(100, 100, 800, 600)

        self.button1 = QPushButton("Import Image", self)
        self.button1.setGeometry(QRect(100, 500, 100, 30))
        self.button1.clicked.connect(self.on_button1_clicked)

        self.button2 = QPushButton("Convert to Gray", self)
        self.button2.setGeometry(QRect(300, 500, 120, 30))
        self.button2.clicked.connect(self.on_button2_clicked)

        self.button3 = QPushButton("Convert to Binary", self)
        self.button3.setGeometry(QRect(500, 500, 120, 30))
        self.button3.clicked.connect(self.on_button3_clicked)

        self.scene1 = QGraphicsScene()
        self.view1 = QGraphicsView(self.scene1, self)
        self.view1.setGeometry(QRect(50, 50, 200, 400))

        self.scene2 = QGraphicsScene()
        self.view2 = QGraphicsView(self.scene2, self)
        self.view2.setGeometry(QRect(300, 50, 200, 400))

        self.scene3 = QGraphicsScene()
        self.view3 = QGraphicsView(self.scene3, self)
        self.view3.setGeometry(QRect(550, 50, 200, 400))

        self.layout = QVBoxLayout()
        self.layout.addWidget(self.button1)
        self.layout.addWidget(self.button2)
        self.layout.addWidget(self.button3)
        self.layout.addWidget(self.view1)
        self.layout.addWidget(self.view2)
        self.layout.addWidget(self.view3)

        self.widget = QWidget()
        self.widget.setLayout(self.layout)
        self.setCentralWidget(self.widget)

    def on_button1_clicked(self):
        file_dialog = QFileDialog()
        image_path, _ = file_dialog.getOpenFileName(self, 'Import Image', '', 'Image files (*.tif)')
        if image_path:
            self.image = QImage(image_path)
            self.scene1.clear()
            self.scene1.addPixmap(QPixmap.fromImage(self.image))
            self.view1.fitInView(self.scene1.sceneRect(), Qt.KeepAspectRatio)

    def on_button2_clicked(self):
        if hasattr(self, 'image'):
            grayscale_image = self.image.convertToFormat(QImage.Format_Grayscale8)
            self.scene2.clear()
            self.scene2.addPixmap(QPixmap.fromImage(grayscale_image))
            self.view2.fitInView(self.scene2.sceneRect(), Qt.KeepAspectRatio)

    def on_button3_clicked(self):
        if hasattr(self, 'image'):
            threshold = 128
            binary_image = self.image.convertToFormat(QImage.Format_Grayscale8)
            for i in range(binary_image.height()):
                for j in range(binary_image.width()):
                    pixel_value = QColor(binary_image.pixel(j, i)).red()
                    if pixel_value > threshold:
                        binary_image.setPixel(j, i, qRgb(255, 255, 255))  # Set white
                    else:
                        binary_image.setPixel(j, i, qRgb(0, 0, 0))  # Set black
            self.scene3.clear()
            self.scene3.addPixmap(QPixmap.fromImage(binary_image))
            self.view3.fitInView(self.scene3.sceneRect(), Qt.KeepAspectRatio)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())