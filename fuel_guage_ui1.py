# -*- coding: utf-8 -*-
################################################################################
## Form generated from reading UI file 'fuel_guage_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6 import QtCore,QtGui,QtWidgets
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
                               QHeaderView, QLabel, QLineEdit, QMainWindow,
                               QMenu, QMenuBar, QPushButton, QSizePolicy,
                               QStackedWidget, QStatusBar, QTabWidget, QTableWidget,
                               QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget, QCheckBox, QMessageBox)
import sys
from Read_csv import Csv_Data
csv_data=Csv_Data('auto_test_plan.csv').read_csv()
Case_Title=['No.','Temperature(C)', 'DelayTime(S)', 'SOC(%)', 'CutOff Volt(V)', 'HoldTime(S)', 'Charge/Discharge']
class Ui_MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.flags_all_=True
        self.setupUi(self)

    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(877, 556)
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
        self.gridLayout_2 = QGridLayout(self.tab_2)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_5 = QLabel(self.tab_2)
        self.label_5.setObjectName(u"label_5")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(1)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_5.sizePolicy().hasHeightForWidth())
        self.label_5.setSizePolicy(sizePolicy2)

        self.gridLayout_2.addWidget(self.label_5, 0, 0, 1, 1)

        self.lineEdit_4 = QLineEdit(self.tab_2)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(9)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.lineEdit_4.sizePolicy().hasHeightForWidth())
        self.lineEdit_4.setSizePolicy(sizePolicy3)

        self.gridLayout_2.addWidget(self.lineEdit_4, 0, 1, 1, 1)

        self.label_6 = QLabel(self.tab_2)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_2.addWidget(self.label_6, 1, 0, 1, 1)

        self.comboBox_3 = QComboBox(self.tab_2)
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.gridLayout_2.addWidget(self.comboBox_3, 1, 1, 1, 1)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.gridLayout = QGridLayout(self.tab)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(self.tab)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.lineEdit = QLineEdit(self.tab)
        self.lineEdit.setObjectName(u"lineEdit")

        self.gridLayout.addWidget(self.lineEdit, 0, 1, 1, 1)

        self.label_2 = QLabel(self.tab)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 0, 2, 1, 1)

        self.lineEdit_2 = QLineEdit(self.tab)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.gridLayout.addWidget(self.lineEdit_2, 0, 3, 1, 1)

        self.comboBox_2 = QComboBox(self.tab)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.gridLayout.addWidget(self.comboBox_2, 0, 4, 1, 1)

        self.stackedWidget = QStackedWidget(self.tab)
        self.stackedWidget.setObjectName(u"stackedWidget")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy4)
        self.stackedWidget.setMinimumSize(QSize(0, 0))
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.horizontalLayout = QHBoxLayout(self.page)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_3 = QLabel(self.page)
        self.label_3.setObjectName(u"label_3")
        sizePolicy2.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy2)
        self.label_3.setMinimumSize(QSize(0, 0))

        self.horizontalLayout.addWidget(self.label_3)

        self.comboBox = QComboBox(self.page)
        self.comboBox.setObjectName(u"comboBox")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(9)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.comboBox.sizePolicy().hasHeightForWidth())
        self.comboBox.setSizePolicy(sizePolicy5)

        self.horizontalLayout.addWidget(self.comboBox)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.horizontalLayout_2 = QHBoxLayout(self.page_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_4 = QLabel(self.page_2)
        self.label_4.setObjectName(u"label_4")
        sizePolicy2.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy2)

        self.horizontalLayout_2.addWidget(self.label_4)

        self.lineEdit_3 = QLineEdit(self.page_2)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        sizePolicy3.setHeightForWidth(self.lineEdit_3.sizePolicy().hasHeightForWidth())
        self.lineEdit_3.setSizePolicy(sizePolicy3)

        self.horizontalLayout_2.addWidget(self.lineEdit_3)

        self.stackedWidget.addWidget(self.page_2)

        self.gridLayout.addWidget(self.stackedWidget, 1, 0, 1, 5)

        self.tabWidget.addTab(self.tab, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.horizontalLayout_3 = QHBoxLayout(self.tab_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_7 = QLabel(self.tab_3)
        self.label_7.setObjectName(u"label_7")
        sizePolicy2.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy2)

        self.horizontalLayout_3.addWidget(self.label_7)

        self.lineEdit_5 = QLineEdit(self.tab_3)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        sizePolicy3.setHeightForWidth(self.lineEdit_5.sizePolicy().hasHeightForWidth())
        self.lineEdit_5.setSizePolicy(sizePolicy3)

        self.horizontalLayout_3.addWidget(self.lineEdit_5)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.gridLayout_3 = QGridLayout(self.tab_4)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_8 = QLabel(self.tab_4)
        self.label_8.setObjectName(u"label_8")
        sizePolicy2.setHeightForWidth(self.label_8.sizePolicy().hasHeightForWidth())
        self.label_8.setSizePolicy(sizePolicy2)

        self.gridLayout_3.addWidget(self.label_8, 0, 0, 1, 1)

        self.lineEdit_6 = QLineEdit(self.tab_4)
        self.lineEdit_6.setObjectName(u"lineEdit_6")
        sizePolicy3.setHeightForWidth(self.lineEdit_6.sizePolicy().hasHeightForWidth())
        self.lineEdit_6.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.lineEdit_6, 0, 1, 1, 1)

        self.label_9 = QLabel(self.tab_4)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_3.addWidget(self.label_9, 1, 0, 1, 1)

        self.lineEdit_7 = QLineEdit(self.tab_4)
        self.lineEdit_7.setObjectName(u"lineEdit_7")

        self.gridLayout_3.addWidget(self.lineEdit_7, 1, 1, 1, 1)

        self.tabWidget.addTab(self.tab_4, "")

        self.verticalLayout_2.addWidget(self.tabWidget)

        self.textEdit = QTextEdit(self.widget_2)
        self.textEdit.setObjectName(u"textEdit")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.textEdit.sizePolicy().hasHeightForWidth())
        self.textEdit.setSizePolicy(sizePolicy6)
        self.textEdit.setMinimumSize(QSize(0, 2))
        self.textEdit.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout_2.addWidget(self.textEdit)

        self.tableWidget = QTableWidget(self.widget_2)

        self.setting_table_view()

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

        self.verticalLayout_2.setStretch(0, 5)
        self.verticalLayout_2.setStretch(1, 1)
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

        self.pushButton_4 = QPushButton(self.widget)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.horizontalLayout_4.addWidget(self.pushButton_4)

        self.pushButton_5 = QPushButton(self.widget)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.horizontalLayout_4.addWidget(self.pushButton_5)


        self.verticalLayout.addWidget(self.widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 877, 33))
        self.menuFILE = QMenu(self.menubar)
        self.menuFILE.setObjectName(u"menuFILE")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        self.menuEdite = QMenu(self.menubar)
        self.menuEdite.setObjectName(u"menuEdite")
        self.menuPLC = QMenu(self.menuEdite)
        self.menuPLC.setObjectName(u"menuPLC")
        self.menuADB_DEV = QMenu(self.menuEdite)
        self.menuADB_DEV.setObjectName(u"menuADB_DEV")
        self.menuDAQ = QMenu(self.menuEdite)
        self.menuDAQ.setObjectName(u"menuDAQ")
        self.menuChamber = QMenu(self.menuEdite)
        self.menuChamber.setObjectName(u"menuChamber")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFILE.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menubar.addAction(self.menuEdite.menuAction())
        self.menuFILE.addAction(self.actioncsv)
        self.menuFILE.addAction(self.actionpath)
        self.menuEdite.addAction(self.menuADB_DEV.menuAction())
        self.menuEdite.addAction(self.menuPLC.menuAction())
        self.menuEdite.addAction(self.menuDAQ.menuAction())
        self.menuEdite.addAction(self.menuChamber.menuAction())
        self.menuPLC.addAction(self.actionIp)
        self.menuADB_DEV.addAction(self.actionIP_4)
        self.menuDAQ.addAction(self.actionIP_5)
        self.menuDAQ.addAction(self.actionUart_2)
        self.menuChamber.addAction(self.actionIP_6)
        self.menuChamber.addAction(self.actionUart)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(3)
        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
        self.fill_tables_data()
        self.pushButton_4.clicked.connect(self.get_checked_rows)
        self.pushButton.clicked.connect(self.add_new_row)
        self.pushButton_2.clicked.connect(self.delete_checked_rows)
        self.pushButton_3.clicked.connect(self.all_row_checked)

    # setupUi
    def setting_table_view(self):
        self.tableWidget.setColumnCount(len(Case_Title))
        self.tableWidget.setHorizontalHeaderLabels(Case_Title)

    def fill_tables_data(self):
        self.tableWidget.setRowCount(len(csv_data))
        # 填充数据到表格
        for row_idx, row_data in enumerate(csv_data):
            for col_idx, cell_data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(cell_data))
                self.tableWidget.setItem(row_idx, col_idx, item)

        self.add_checkbox_to_first_column()
        self.tableWidget.viewport().update()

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


    def get_checked_rows(self):
        """获取所有勾选的行"""
        checked_rows = []
        for row in range(self.tableWidget.rowCount()):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox and checkbox.isChecked():
                    data_text=[ self.tableWidget.item(row, i).text() for i in range(self.tableWidget.columnCount())]
                    checked_rows.append(data_text)
        if checked_rows:
            print("勾选的行：")
            for row_info in checked_rows:
                print(row_info)
        else:
            print("暂无勾选的行")
            QMessageBox.information(self, "提示", "暂无勾选的行！")

    # 新增核心函数：删除选中的行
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
            self.label_5.setText(QCoreApplication.translate("MainWindow", u"IP", None))
            self.label_6.setText(QCoreApplication.translate("MainWindow", u"Uart", None))
            self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"ADB_DEV", None))
            self.label.setText(QCoreApplication.translate("MainWindow", u"Chanel_1", None))
            self.label_2.setText(QCoreApplication.translate("MainWindow", u"Chanel_2", None))
            self.label_3.setText(QCoreApplication.translate("MainWindow", u"Uartt", None))
            self.label_4.setText(QCoreApplication.translate("MainWindow", u"IP", None))
            self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"DAQ", None))
            self.label_7.setText(QCoreApplication.translate("MainWindow", u"IP", None))
            self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"PLC", None))
            self.label_8.setText(QCoreApplication.translate("MainWindow", u"IP", None))
            self.label_9.setText(QCoreApplication.translate("MainWindow", u"Uart", None))
            self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"Chamber", None))
            __sortingEnabled = self.tableWidget.isSortingEnabled()
            self.tableWidget.setSortingEnabled(False)
            self.tableWidget.setSortingEnabled(__sortingEnabled)
            self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Add", None))
            self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
            self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
            self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Run", None))
            self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
            self.menuFILE.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
            self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
            self.menuEdite.setTitle(QCoreApplication.translate("MainWindow", u"Edite", None))
            self.menuPLC.setTitle(QCoreApplication.translate("MainWindow", u"PLC", None))
            self.menuADB_DEV.setTitle(QCoreApplication.translate("MainWindow", u"ADB_DEV", None))
            self.menuDAQ.setTitle(QCoreApplication.translate("MainWindow", u"DAQ", None))
            self.menuChamber.setTitle(QCoreApplication.translate("MainWindow", u"Chamber", None))
        # retranslateUi

if __name__=="__main__":
    app = QtWidgets.QApplication(sys.argv)
    ui = Ui_MainWindow()
    MainWindow = QtWidgets.QMainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())