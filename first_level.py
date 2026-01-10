# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'first_level.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGroupBox, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)
from fuel_guage_ui import Ui_Fuel_Gauge_MainWindow
class Ui_MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.fuel_gauge_window = None  # 窗口引用
        self.is_window_open = False  # 窗口打开状态标志
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(286, 480)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMaximumSize(QSize(16777211, 16777215))
        self.vboxLayout = QVBoxLayout(self.groupBox)
        self.vboxLayout.setObjectName(u"vboxLayout")
        self.comboBox = QComboBox(self.groupBox)
        self.comboBox.addItems(['test1','test2'])
        self.comboBox.setObjectName(u"comboBox")

        self.vboxLayout.addWidget(self.comboBox)

        self.pushButton = QPushButton(self.groupBox)
        self.pushButton.setObjectName(u"pushButton")

        self.vboxLayout.addWidget(self.pushButton)


        self.verticalLayout.addWidget(self.groupBox)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 286, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
        self.button_func()
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Function_Panel", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Run_Test", None))
    # retranslateUi
    def button_func(self):
        self.pushButton.clicked.connect(lambda: self.run_test())

    def run_test(self):
        selected_test = self.comboBox.currentIndex()
        selected_text = self.comboBox.currentText()

        print(f"选择的索引: {selected_test}, 选择的文本: {selected_text}")

        if selected_text == 'test1' or selected_test == 0:
            # 检查窗口是否已打开
            if not self.is_window_open:
                # 创建并显示窗口
                self.fuel_gauge_window = Ui_Fuel_Gauge_MainWindow()
                # 连接窗口关闭信号
                self.fuel_gauge_window.destroyed.connect(self.on_fuel_gauge_window_closed)
                self.fuel_gauge_window.closeEvent = self.on_fuel_gauge_window_closed_event
                self.fuel_gauge_window.show()
                self.is_window_open = True  # 更新窗口状态
                print("已打开燃料表窗口")
            else:
                print("燃料表窗口已打开，无法重复打开")

        elif selected_text == 'test2' or selected_test == 1:
            print("test2功能未实现")
        else:
            print("未知选择")

    def on_fuel_gauge_window_closed(self):
        """窗口关闭信号处理函数"""
        self.is_window_open = False
        self.fuel_gauge_window = None
        print("燃料表窗口已关闭")

    def on_fuel_gauge_window_closed_event(self, event):
        """窗口关闭事件处理函数"""
        self.is_window_open = False
        self.fuel_gauge_window = None
        print("燃料表窗口已关闭")
        event.accept()  # 接受关闭事件

if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    app.setStyle("WindowsVista")  # Fusion是一个跨平台的浅色样式
    ui = Ui_MainWindow()
    ui.setupUi(ui)
    ui.show()
    sys.exit(app.exec_())
