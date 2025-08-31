import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QGraphicsScene, QGraphicsPixmapItem
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.uic import loadUi
import cv2
import numpy as np

class ImageProcessor(QMainWindow):
    def __init__(self):
        super(ImageProcessor, self).__init__()
        loadUi('image_processor.ui', self)
        
        self.pushButton_Load_Image.clicked.connect(self.load_image)
        self.pushButton_preview_hsv.clicked.connect(self.preview_hsv)
        
    def load_image(self):
        imagePath, _ = QFileDialog.getOpenFileName(self, "Open Image", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if imagePath:
            image = cv2.imread(imagePath)
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            h, w, ch = image.shape
            bytesPerLine = ch * w
            qImg = QImage(image.data, w, h, bytesPerLine, QImage.Format_RGB888)
            pixmap = QPixmap.fromImage(qImg)
            self.graphicsView_Load_Image.setScene(self._create_scene(pixmap))
    
    def _create_scene(self, pixmap):
        scene = QGraphicsScene()
        scene.addPixmap(pixmap)
        return scene
    
    def preview_hsv(self):
        scene = self.graphicsView_Load_Image.scene()
        if scene is None:
            return
        
        channel = self.comboBox_hsv.currentText()
        pixmap_item = scene.items()[0]
        image = pixmap_item.pixmap().toImage()
        img = np.array(image.convertToFormat(QImage.Format_RGB888))
        hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
        
        if channel == 'Hue':
            channel_img = hsv[:,:,0]
        elif channel == 'Saturation':
            channel_img = hsv[:,:,1]
        elif channel == 'Value':
            channel_img = hsv[:,:,2]
        else:
            return
        
        channel_img = cv2.cvtColor(channel_img, cv2.COLOR_GRAY2RGB)
        h, w, ch = channel_img.shape
        bytesPerLine = ch * w
        qImg = QImage(channel_img.data, w, h, bytesPerLine, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qImg)
        self.graphicsView_filter.setScene(self._create_scene(pixmap))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainWindow = ImageProcessor()
    mainWindow.show()
    sys.exit(app.exec_())
