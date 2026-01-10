# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'fuel_guage_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

import time
from PySide6 import QtWidgets
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt, Signal, QThread, QTimer)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
                               QLabel, QLineEdit, QMainWindow, QMenu,
                               QMenuBar, QPushButton, QSizePolicy, QStatusBar,
                               QTabWidget, QTableWidget, QTableWidgetItem, QTextEdit,
                               QVBoxLayout, QWidget, QMessageBox, QCheckBox, QFileDialog, QPlainTextEdit)
from Read_csv import Csv_Data

Case_Title=['No.','Temperature(C)', 'DelayTime(S)', 'SOC(%)', 'CutOff Volt(V)', 'HoldTime(S)', 'Charge/Discharge']

class Ui_Fuel_Gauge_MainWindow(QMainWindow):
    def __init__(self, ):
        super().__init__()
        self.flags_all_=False
        self.setupUi(self)
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(804, 583)
        self.actioncsv = QAction(MainWindow)
        self.actioncsv.setObjectName(u"actioncsv")
        self.actionpath = QAction(MainWindow)
        self.actionpath.setObjectName(u"actionpath")
        self.actionIP = QAction(MainWindow)
        self.actionIP.setObjectName(u"actionIP")
        self.actionIP_2 = QAction(MainWindow)
        self.actionIP_2.setObjectName(u"actionIP_2")
        self.actionIP_3 = QAction(MainWindow)
        self.actionIP_3.setObjectName(u"actionIP_3")
        self.actionIP_4 = QAction(MainWindow)
        self.actionIP_4.setObjectName(u"actionIP_4")
        self.actionIp = QAction(MainWindow)
        self.actionIp.setObjectName(u"actionIp")
        self.actionIP_5 = QAction(MainWindow)
        self.actionIP_5.setObjectName(u"actionIP_5")
        self.actionIP_6 = QAction(MainWindow)
        self.actionIP_6.setObjectName(u"actionIP_6")
        self.actionUart = QAction(MainWindow)
        self.actionUart.setObjectName(u"actionUart")
        self.actionUart_2 = QAction(MainWindow)
        self.actionUart_2.setObjectName(u"actionUart_2")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(self.widget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.tabWidget = QTabWidget(self.widget_2)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(7)
        sizePolicy1.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy1)
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.verticalLayout_6 = QVBoxLayout(self.tab_2)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_5 = QLabel(self.tab_2)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_3.addWidget(self.label_5)

        self.lineEdit_7 = QLineEdit(self.tab_2)
        self.lineEdit_7.setObjectName(u"lineEdit_7")

        self.horizontalLayout_3.addWidget(self.lineEdit_7)

        self.lineEdit_9 = QLineEdit(self.tab_2)
        self.lineEdit_9.setObjectName(u"lineEdit_9")

        self.horizontalLayout_3.addWidget(self.lineEdit_9)

        self.pushButton_9 = QPushButton(self.tab_2)
        self.pushButton_9.setObjectName(u"pushButton_9")

        self.horizontalLayout_3.addWidget(self.pushButton_9)

        self.horizontalLayout_3.setStretch(0, 1)
        self.horizontalLayout_3.setStretch(1, 3)
        self.horizontalLayout_3.setStretch(2, 1)
        self.horizontalLayout_3.setStretch(3, 1)

        self.verticalLayout_6.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_6 = QLabel(self.tab_2)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_8.addWidget(self.label_6)

        self.lineEdit_6 = QLineEdit(self.tab_2)
        self.lineEdit_6.setObjectName(u"lineEdit_6")

        self.horizontalLayout_8.addWidget(self.lineEdit_6)

        self.horizontalLayout_8.setStretch(0, 1)
        self.horizontalLayout_8.setStretch(1, 4)

        self.verticalLayout_6.addLayout(self.horizontalLayout_8)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_3 = QVBoxLayout(self.tab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.tab)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.lineEdit = QLineEdit(self.tab)
        self.lineEdit.setObjectName(u"lineEdit")

        self.horizontalLayout_2.addWidget(self.lineEdit)

        self.label_2 = QLabel(self.tab)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.lineEdit_2 = QLineEdit(self.tab)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.horizontalLayout_2.addWidget(self.lineEdit_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.comboBox_2 = QComboBox(self.tab)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.horizontalLayout.addWidget(self.comboBox_2)

        self.comboBox = QComboBox(self.tab)
        self.comboBox.setObjectName(u"comboBox")

        self.horizontalLayout.addWidget(self.comboBox)

        self.pushButton_7 = QPushButton(self.tab)
        self.pushButton_7.setObjectName(u"pushButton_7")

        self.horizontalLayout.addWidget(self.pushButton_7)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 3)
        self.horizontalLayout.setStretch(2, 1)

        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.tabWidget.addTab(self.tab, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.verticalLayout_7 = QVBoxLayout(self.tab_3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.comboBox_5 = QComboBox(self.tab_3)
        self.comboBox_5.addItem("")
        self.comboBox_5.addItem("")
        self.comboBox_5.setObjectName(u"comboBox_5")

        self.horizontalLayout_10.addWidget(self.comboBox_5)

        self.comboBox_6 = QComboBox(self.tab_3)
        self.comboBox_6.addItem("")
        self.comboBox_6.setObjectName(u"comboBox_6")

        self.horizontalLayout_10.addWidget(self.comboBox_6)

        self.comboBox_7 = QComboBox(self.tab_3)
        self.comboBox_7.addItem("")
        self.comboBox_7.addItem("")
        self.comboBox_7.setObjectName(u"comboBox_7")

        self.horizontalLayout_10.addWidget(self.comboBox_7)

        self.horizontalLayout_10.setStretch(0, 2)
        self.horizontalLayout_10.setStretch(1, 2)
        self.horizontalLayout_10.setStretch(2, 2)

        self.verticalLayout_7.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_7 = QLabel(self.tab_3)
        self.label_7.setObjectName(u"label_7")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(1)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy2)

        self.horizontalLayout_11.addWidget(self.label_7)

        self.lineEdit_5 = QLineEdit(self.tab_3)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(9)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.lineEdit_5.sizePolicy().hasHeightForWidth())
        self.lineEdit_5.setSizePolicy(sizePolicy3)

        self.horizontalLayout_11.addWidget(self.lineEdit_5)

        self.pushButton_12 = QPushButton(self.tab_3)
        self.pushButton_12.setObjectName(u"pushButton_12")

        self.horizontalLayout_11.addWidget(self.pushButton_12)

        self.horizontalLayout_11.setStretch(0, 1)
        self.horizontalLayout_11.setStretch(1, 3)
        self.horizontalLayout_11.setStretch(2, 1)

        self.verticalLayout_7.addLayout(self.horizontalLayout_11)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.verticalLayout_4 = QVBoxLayout(self.tab_4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_3 = QLabel(self.tab_4)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_7.addWidget(self.label_3)

        self.lineEdit_3 = QLineEdit(self.tab_4)
        self.lineEdit_3.setObjectName(u"lineEdit_3")

        self.horizontalLayout_7.addWidget(self.lineEdit_3)

        self.label_4 = QLabel(self.tab_4)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_7.addWidget(self.label_4)

        self.lineEdit_4 = QLineEdit(self.tab_4)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.horizontalLayout_7.addWidget(self.lineEdit_4)

        self.pushButton_13 = QPushButton(self.tab_4)
        self.pushButton_13.setObjectName(u"pushButton_13")

        self.horizontalLayout_7.addWidget(self.pushButton_13)


        self.verticalLayout_4.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.comboBox_3 = QComboBox(self.tab_4)
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.horizontalLayout_6.addWidget(self.comboBox_3)

        self.comboBox_4 = QComboBox(self.tab_4)
        self.comboBox_4.setObjectName(u"comboBox_4")

        self.horizontalLayout_6.addWidget(self.comboBox_4)

        self.pushButton_8 = QPushButton(self.tab_4)
        self.pushButton_8.setObjectName(u"pushButton_8")

        self.horizontalLayout_6.addWidget(self.pushButton_8)

        self.horizontalLayout_6.setStretch(0, 1)
        self.horizontalLayout_6.setStretch(1, 3)
        self.horizontalLayout_6.setStretch(2, 1)

        self.verticalLayout_4.addLayout(self.horizontalLayout_6)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.verticalLayout_5 = QVBoxLayout(self.tab_5)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.lineEdit_10 = QLineEdit(self.tab_5)
        self.lineEdit_10.setObjectName(u"lineEdit_10")

        self.horizontalLayout_9.addWidget(self.lineEdit_10)

        self.pushButton_10 = QPushButton(self.tab_5)
        self.pushButton_10.setObjectName(u"pushButton_10")

        self.horizontalLayout_9.addWidget(self.pushButton_10)

        self.pushButton_11 = QPushButton(self.tab_5)
        self.pushButton_11.setObjectName(u"pushButton_11")

        self.horizontalLayout_9.addWidget(self.pushButton_11)

        self.horizontalLayout_9.setStretch(0, 3)
        self.horizontalLayout_9.setStretch(1, 1)
        self.horizontalLayout_9.setStretch(2, 1)

        self.verticalLayout_5.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.lineEdit_8 = QLineEdit(self.tab_5)
        self.lineEdit_8.setObjectName(u"lineEdit_8")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(5)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.lineEdit_8.sizePolicy().hasHeightForWidth())
        self.lineEdit_8.setSizePolicy(sizePolicy4)

        self.horizontalLayout_5.addWidget(self.lineEdit_8)

        self.pushButton_6 = QPushButton(self.tab_5)
        self.pushButton_6.setObjectName(u"pushButton_6")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(1)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.pushButton_6.sizePolicy().hasHeightForWidth())
        self.pushButton_6.setSizePolicy(sizePolicy5)

        self.horizontalLayout_5.addWidget(self.pushButton_6)

        self.horizontalLayout_5.setStretch(0, 3)
        self.horizontalLayout_5.setStretch(1, 1)

        self.verticalLayout_5.addLayout(self.horizontalLayout_5)

        self.tabWidget.addTab(self.tab_5, "")

        self.verticalLayout_2.addWidget(self.tabWidget)

        self.plainTextEdit = QPlainTextEdit(self.widget_2)
        self.plainTextEdit.setObjectName(u"plainTextEdit")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.plainTextEdit.sizePolicy().hasHeightForWidth())
        self.plainTextEdit.setSizePolicy(sizePolicy6)
        self.plainTextEdit.setMinimumSize(QSize(0, 2))
        self.plainTextEdit.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout_2.addWidget(self.plainTextEdit)

        self.tableWidget = QTableWidget(self.widget_2)

        self.tableWidget.setObjectName(u"tableWidget")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy7.setHorizontalStretch(10)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.tableWidget.sizePolicy().hasHeightForWidth())
        self.tableWidget.setSizePolicy(sizePolicy7)
        self.tableWidget.setMinimumSize(QSize(0, 0))
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget.horizontalHeader().setProperty("showSortIndicator", False)

        self.verticalLayout_2.addWidget(self.tableWidget)

        self.verticalLayout_2.setStretch(0, 4)
        self.verticalLayout_2.setStretch(1, 2)
        self.verticalLayout_2.setStretch(2, 5)

        self.verticalLayout.addWidget(self.widget_2)

        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton = QPushButton(self.widget)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout_4.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.widget)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayout_4.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.widget)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayout_4.addWidget(self.pushButton_3)

        self.pushButton_5 = QPushButton(self.widget)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.horizontalLayout_4.addWidget(self.pushButton_5)

        self.pushButton_4 = QPushButton(self.widget)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.horizontalLayout_4.addWidget(self.pushButton_4)


        self.verticalLayout.addWidget(self.widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 804, 33))
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        self.menuHELP = QMenu(self.menubar)
        self.menuHELP.setObjectName(u"menuHELP")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuHelp.menuAction())
        self.menubar.addAction(self.menuHELP.menuAction())

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(4)

        QMetaObject.connectSlotsByName(MainWindow)
        self.setting_table_view()
        # self.fill_tables_data()
        self.comboBox_2.addItems(['USB','IP'])
        self.comboBox_5.addItems(['right','left'])
        self.comboBox_6.addItems(['1'])
        self.comboBox_7.addItems(['Charge','Discharge'])
        self.comboBox_3.addItems(['USB','IP'])
        self.pushButton_4.clicked.connect(self.get_checked_rows)
        self.pushButton.clicked.connect(self.add_new_row)
        self.pushButton_2.clicked.connect(self.delete_checked_rows)
        self.pushButton_3.clicked.connect(self.all_row_checked)
        self.pushButton_10.clicked.connect(lambda: self.select_csv_file())
        self.pushButton_6.clicked.connect(lambda: self.select_folder_())
        self.pushButton_11.clicked.connect(self.add_new_testcase)
    # setupUi

    def setting_table_view(self):
        self.tableWidget.setColumnCount(len(Case_Title))
        self.tableWidget.setHorizontalHeaderLabels(Case_Title)

    def fill_tables_data(self):
        csv_data = Csv_Data(self.lineEdit_10.text()).read_csv()
        self.tableWidget.setRowCount(len(csv_data))
        # 填充数据到表格
        for row_idx, row_data in enumerate(csv_data):
            for col_idx, cell_data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(cell_data))
                self.tableWidget.setItem(row_idx, col_idx, item)

        self.add_checkbox_to_first_column()
        self.tableWidget.viewport().update()
        # self.tableWidget.update(self.tableWidget.rect())

    def add_checkbox_to_first_column(self,target_row=None):
        # """为表格每一行的第一列添加复选框"""
        # 确定要处理的行范围
        if target_row is not None:
            # 仅处理指定行
            rows = [target_row]
        else:
            # 遍历所有行（初始加载时用）
            rows = range(self.tableWidget.rowCount())
        for row in rows:
            # 先判断该行是否已有复选框，避免重复创建（关键！）
            existing_widget = self.tableWidget.cellWidget(row, 0)
            if existing_widget is not None:
                continue  # 已有复选框，跳过
            checkbox = QCheckBox()
            checkbox.setChecked(True)
            # 让复选框在单元格中居中显示（关键：用QWidget包裹+布局）
            cell_widget = QWidget()
            layout = QHBoxLayout(cell_widget)
            layout.addWidget(checkbox)
            layout.setAlignment(Qt.AlignCenter)  # 居中
            layout.setContentsMargins(0, 0, 0, 0)  # 去掉边距，适配单元格

            # 将包裹后的复选框设置为第一列单元格的控件
            self.tableWidget.setCellWidget(row, 0, cell_widget)

    def add_new_testcase(self):
        """动态添加一行，并自动为第一列添加复选框"""
        # 添加新行
        csv_data = Csv_Data(self.lineEdit_10.text()).read_csv()
        new_row = self.tableWidget.rowCount()
        if new_row==0:
            self.fill_tables_data()
        else:
            for index,items in enumerate(csv_data):
                self.tableWidget.insertRow(new_row+index)
                for col,item in enumerate(items):
                    # 填充新行示例数据
                    name_item = QTableWidgetItem(f"{item}")
                    # name_item.setTextAlignment(Qt.AlignCenter)
                    self.tableWidget.setItem(new_row+index, col, name_item)
                self.add_checkbox_to_first_column(target_row=new_row+index)
            self.tableWidget.viewport().update()

    def add_new_row(self):
        """动态添加一行，并自动为第一列添加复选框"""
        # 添加新行
        new_row = self.tableWidget.rowCount()
        self.tableWidget.insertRow(new_row)
        # 为新行第一列添加复选框（复用已有方法）
        self.add_checkbox_to_first_column(target_row=new_row)
        for col in range(self.tableWidget.columnCount()):
            # 填充新行示例数据
            name_item = QTableWidgetItem(f"")
            name_item.setTextAlignment(Qt.AlignCenter)
            self.tableWidget.setItem(new_row, col, name_item)

    def set_tableLine_color(self,row,color):
        """设置指定行的背景颜色"""
        # 创建一个QBrush对象，设置为指定颜色
        brush = QBrush(QColor(color))
        # 遍历行的所有列，设置背景颜色
        for col in range(self.tableWidget.columnCount()):
            item = self.tableWidget.item(row, col)
            if item:
                item.setBackground(brush)
        self.tableWidget.repaint()

    def update_running_status(self,row_text,row):
        self.textEdit.clear()
        # QTimer.singleShot(0, lambda rt=row_text: self.textEdit.setText(rt))
        self.textEdit.setText(row_text)
        # 强制刷新UI，确保数据立即显示
        # QApplication.processEvents()
        # self.textEdit.update()  # 请求textEdit重绘
        self.textEdit.repaint()
        # 将当前勾选行设置为黄色背景
        # yellow_brush = QBrush(QColor(255, 255, 0))  # 创建黄色画笔
        # for col in range(self.tableWidget.columnCount()):
        #     item = self.tableWidget.item(row, col)
        #     if item:
        #         item.setBackground(yellow_brush)
        self.set_tableLine_color(row,'yellow')
        # self.tableWidget.repaint()
        # # 强制刷新UI，确保数据立即显示
        # QApplication.processEvents()
        # 或对整个表格进行更新
        # self.textEdit.update()  # 请求textEdit重绘
        # self.tableWidget.viewport().update()

    def get_checked_rows(self):
        """获取所有勾选的行并在textEdit中实时逐条显示"""
        # 清空textEdit以便显示新的结果
        self.textEdit.clear()

        # 在textEdit中显示标题
        self.textEdit.append("勾选的行：")

        found_checked = False
        row_number = 1

        # 直接遍历表格，处理每条勾选的行数据
        for row in range(self.tableWidget.rowCount()):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox and checkbox.isChecked():
                    found_checked = True
                    # 获取当前行所有列的数据
                    data_text = [self.tableWidget.item(row, i).text() for i in
                                 range(self.tableWidget.columnCount())]
                    # 格式化行信息
                    row_text = f"行 {row_number}: " + ", ".join(data_text)
                    # 打印到控制台
                    print(data_text)
                    # 立即追加到textEdit
                    self.update_running_status(row_text,row)
                    time.sleep(1)
                    row_number += 1
            self.set_tableLine_color(row, 'green')

        if not found_checked:
            message = "暂无勾选的行！"
            print(message)
            # 清空之前的标题
            self.textEdit.setText(message)
            QMessageBox.information(self, "提示", message)

    def delete_checked_rows(self):
        """删除所有勾选了复选框的行"""
        # 第一步：收集所有勾选的行号（先收集，再删除，避免遍历中行号错乱）
        checked_row_indexes = []
        for row in range(self.tableWidget.rowCount()):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox and checkbox.isChecked():
                    checked_row_indexes.append(row)

        # 无选中行时提示
        if not checked_row_indexes:
            QMessageBox.warning(self, "警告", "请先勾选要删除的行！")
            return

        # 第二步：逆序删除行（关键！正序删除会导致后续行号偏移，漏删/错删）
        # 比如先删行0，行1会变成行0，再删行1就会删原行2，出错
        for row in sorted(checked_row_indexes, reverse=True):
            self.tableWidget.removeRow(row)

        # 提示删除成功
        QMessageBox.information(self, "成功", f"已删除{len(checked_row_indexes)}行！")
        print(f"已删除{len(checked_row_indexes)}行，剩余行数：{self.tableWidget.rowCount()}")

    def select_all_rows(self):
        """勾选表格中所有行的复选框"""
        row_count = self.tableWidget.rowCount()
        if row_count == 0:
            QMessageBox.warning(self, "提示", "表格暂无数据！")
            return

        for row in range(row_count):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox:
                    checkbox.setChecked(True)
        QMessageBox.information(self, "成功", "已全选所有行！")
        print(f"已全选{row_count}行")

    def deselect_all_rows(self):
        """取消勾选表格中所有行的复选框"""
        row_count = self.tableWidget.rowCount()
        if row_count == 0:
            QMessageBox.warning(self, "提示", "表格暂无数据！")
            return

        for row in range(row_count):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox:
                    checkbox.setChecked(False)

        QMessageBox.information(self, "成功", "已取消全选所有行！")
        print("已取消全选所有行")

    def all_row_checked(self):
        if self.flags_all_:
            self.deselect_all_rows()
            self.flags_all_=False
        else:
            self.select_all_rows()
            self.flags_all_ = True

    def select_folder_(self):
        self.folder_path = QFileDialog.getExistingDirectory(self, '选择文件夹')
        if self.folder_path:
            self.lineEdit_8.setText(self.folder_path)

    def select_csv_file(self):
        self.file_path = QFileDialog.getOpenFileName(self, '选择文件', '', 'CSV Files (*.csv)')[0]
        if self.file_path:
            self.lineEdit_10.setText(self.file_path)


    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actioncsv.setText(QCoreApplication.translate("MainWindow", u"csv", None))
        self.actionpath.setText(QCoreApplication.translate("MainWindow", u"path", None))
        self.actionIP.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIP_2.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIP_3.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIP_4.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIp.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIP_5.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionIP_6.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.actionUart.setText(QCoreApplication.translate("MainWindow", u"Uart", None))
        self.actionUart_2.setText(QCoreApplication.translate("MainWindow", u"Uart", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"WIFI_connect", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Devices_IP:", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"ADB_DEV", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u" Chanel_1:", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u" Chanel_2:", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"Flash", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"DAQ", None))

        self.label_7.setText(QCoreApplication.translate("MainWindow", u"IP:", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"PLC", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Set_TEM", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Target_TEM", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"Run_Chamber", None))

        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"Flash", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"Chamber", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"CSV_Path", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"Add_TestCase", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"Save_Path", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), QCoreApplication.translate("MainWindow", u"FilePath", None))

        __sortingEnabled = self.tableWidget.isSortingEnabled()
        self.tableWidget.setSortingEnabled(False)
        self.tableWidget.setSortingEnabled(__sortingEnabled)

        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"ALL", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Run", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"INFO", None))
        self.menuHELP.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

# if __name__ == "__main__":
#     import sys
#     app = QApplication(sys.argv)
#     app.setStyle("WindowsVista")  # Fusion是一个跨平台的浅色样式
#     MainWindow = QMainWindow()
#     ui = Ui_Fuel_Gauge_MainWindow()
#     ui.setupUi(MainWindow)
#     MainWindow.show()
#     sys.exit(app.exec_())
