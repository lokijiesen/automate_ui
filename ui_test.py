import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTableWidget, QTableWidgetItem,
    QCheckBox, QWidget, QVBoxLayout, QPushButton, QHBoxLayout,
    QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt


class TableWithCheckBox(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("表格复选框（新增行不影响选中状态）")
        self.resize(600, 400)

        # 1. 创建中心部件和布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # 2. 创建QTableWidget并初始化
        self.tableWidget = QTableWidget()
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["选择", "姓名", "年龄"])
        self.tableWidget.setRowCount(5)

        # 3. 为初始行添加复选框（遍历所有行）
        self.add_checkbox_to_first_column()

        # 4. 调整列宽
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.tableWidget.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)

        # 5. 按钮布局
        btn_layout = QHBoxLayout()
        add_row_btn = QPushButton("新增一行")
        add_row_btn.clicked.connect(self.add_new_row)

        get_checked_btn = QPushButton("获取勾选的行")
        get_checked_btn.clicked.connect(self.get_checked_rows)

        select_all_btn = QPushButton("全选")
        select_all_btn.clicked.connect(self.select_all_rows)
        select_all_btn.setStyleSheet("background-color: #2196F3; color: white;")

        deselect_all_btn = QPushButton("取消全选")
        deselect_all_btn.clicked.connect(self.deselect_all_rows)

        delete_checked_btn = QPushButton("删除选中行")
        delete_checked_btn.clicked.connect(self.delete_checked_rows)
        delete_checked_btn.setStyleSheet("background-color: #ff4444; color: white;")

        btn_layout.addWidget(add_row_btn)
        btn_layout.addWidget(get_checked_btn)
        btn_layout.addWidget(select_all_btn)
        btn_layout.addWidget(deselect_all_btn)
        btn_layout.addWidget(delete_checked_btn)

        # 添加控件到主布局
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.tableWidget)

        # 填充示例数据
        self.fill_sample_data()

    def add_checkbox_to_first_column(self, target_row=None):
        """
        为表格第一列添加复选框（核心重构：支持指定单行，避免覆盖所有行）
        :param target_row: 可选，指定仅给某一行添加；None则遍历所有行
        """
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

            # 创建复选框（逻辑和原代码一致）
            checkbox = QCheckBox()
            cell_widget = QWidget()
            layout = QHBoxLayout(cell_widget)
            layout.addWidget(checkbox)
            layout.setAlignment(Qt.AlignCenter)
            layout.setContentsMargins(0, 0, 0, 0)

            self.tableWidget.setCellWidget(row, 0, cell_widget)
            # 绑定勾选事件（注意行号要正确传递）
            checkbox.stateChanged.connect(
                lambda state, r=row: self.on_checkbox_click(state, r)
            )

    def fill_sample_data(self):
        """填充表格示例数据"""
        sample_data = [
            ("张三", "25"),
            ("李四", "30"),
            ("王五", "28"),
            ("赵六", "35"),
            ("钱七", "22")
        ]
        for row, (name, age) in enumerate(sample_data):
            name_item = QTableWidgetItem(name)
            name_item.setTextAlignment(Qt.AlignCenter)
            self.tableWidget.setItem(row, 1, name_item)

            age_item = QTableWidgetItem(age)
            age_item.setTextAlignment(Qt.AlignCenter)
            self.tableWidget.setItem(row, 2, age_item)

    def add_new_row(self):
        """动态添加一行（仅给新行加复选框，不影响原有行）"""
        # 1. 添加新行
        new_row = self.tableWidget.rowCount()
        self.tableWidget.insertRow(new_row)

        # 2. 仅给新行添加复选框（核心修改：指定target_row=new_row）
        self.add_checkbox_to_first_column(target_row=new_row)

        # 3. 填充新行示例数据
        name_item = QTableWidgetItem(f"新用户{new_row + 1}")
        name_item.setTextAlignment(Qt.AlignCenter)
        self.tableWidget.setItem(new_row, 1, name_item)

        age_item = QTableWidgetItem("未知")
        age_item.setTextAlignment(Qt.AlignCenter)
        self.tableWidget.setItem(new_row, 2, age_item)

        print(f"新增第{new_row + 1}行，原有行选中状态不受影响")

    def on_checkbox_click(self, state, row):
        """复选框勾选状态变化的回调"""
        if state == Qt.Checked:
            print(f"第{row + 1}行已勾选")
        else:
            print(f"第{row + 1}行取消勾选")

    def get_checked_rows(self):
        """获取所有勾选的行"""
        checked_rows = []
        for row in range(self.tableWidget.rowCount()):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox and checkbox.isChecked():
                    name = self.tableWidget.item(row, 1).text()
                    age = self.tableWidget.item(row, 2).text()
                    checked_rows.append({
                        "行号": row + 1,
                        "姓名": name,
                        "年龄": age
                    })
        if checked_rows:
            print("勾选的行：")
            for row_info in checked_rows:
                print(row_info)
        else:
            print("暂无勾选的行")
            QMessageBox.information(self, "提示", "暂无勾选的行！")

    def delete_checked_rows(self):
        """删除所有勾选了复选框的行"""
        checked_row_indexes = []
        for row in range(self.tableWidget.rowCount()):
            cell_widget = self.tableWidget.cellWidget(row, 0)
            if cell_widget:
                checkbox = cell_widget.findChild(QCheckBox)
                if checkbox and checkbox.isChecked():
                    checked_row_indexes.append(row)

        if not checked_row_indexes:
            QMessageBox.warning(self, "警告", "请先勾选要删除的行！")
            return

        for row in sorted(checked_row_indexes, reverse=True):
            self.tableWidget.removeRow(row)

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


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TableWithCheckBox()
    window.show()
    sys.exit(app.exec())
