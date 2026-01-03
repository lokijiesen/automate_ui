# import sys
# import time
# from PySide6.QtCore import Signal, Qt, QThread
# from PySide6.QtWidgets import (
#     QApplication, QMainWindow, QWidget, QVBoxLayout,
#     QTextEdit, QPushButton
# )
#
# # 子线程类（模拟耗时任务，不能直接操作UI）
# class WorkThread(QThread):
#     # 自定义信号：传递耗时任务产生的文本
#     task_result_signal = Signal(str)
#
#     def run(self):
#         """线程执行的耗时任务"""
#         for i in range(5):
#             # 模拟耗时操作（比如读取文件、网络请求）
#             time.sleep(1)
#             # 产生文本，通过emit传递到主线程
#             self.task_result_signal.emit(f"耗时任务执行中... 第{i+1}步完成")
#         # 任务结束发送最终文本
#         self.task_result_signal.emit("✅ 耗时任务执行完成！")
#
# class TextEditThreadEmitDemo(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("跨线程emit更新TextEdit")
#         self.resize(600, 400)
#
#         central_widget = QWidget()
#         self.setCentralWidget(central_widget)
#         layout = QVBoxLayout(central_widget)
#
#         self.text_edit = QTextEdit()
#         self.text_edit.setPlaceholderText("耗时任务的日志会显示在这里...")
#
#         start_btn = QPushButton("启动耗时任务（跨线程）")
#         start_btn.clicked.connect(self.start_work_thread)
#
#         layout.addWidget(start_btn)
#         layout.addWidget(self.text_edit)
#
#     def start_work_thread(self):
#         """启动子线程"""
#         self.text_edit.clear()  # 清空原有内容
#         self.thread = WorkThread()
#         # 绑定子线程的信号到UI更新槽函数
#         self.thread.task_result_signal.connect(self.append_log)
#         # 启动线程
#         self.thread.start()
#
#     def append_log(self, text):
#         """槽函数：追加日志到TextEdit（主线程操作UI）"""
#         self.text_edit.append(text)
#         # 滚动到最新行（可选）
#         self.text_edit.verticalScrollBar().setValue(
#             self.text_edit.verticalScrollBar().maximum()
#         )
#
# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = TextEditThreadEmitDemo()
#     window.show()
#     sys.exit(app.exec())
import sys
import time
from PySide6.QtCore import Signal, Qt, QThread
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QTextEdit, QPushButton, QLineEdit, QLabel, QHBoxLayout
)


# 子线程类：支持接收传入参数，处理后回传多参数结果
class WorkThread(QThread):
    # 步骤1：声明多参数自定义信号（任务名:str, 步数:int, 是否成功:bool, 结果描述:str）
    task_result_signal = Signal(str, int, bool, str)

    def __init__(self, task_name: str, loop_count: int):
        """
        子线程初始化：接收外部传入的参数
        :param task_name: 任务名称（传入参数1）
        :param loop_count: 循环次数（传入参数2）
        """
        super().__init__()
        # 保存传入的参数为实例变量，供run方法使用
        self.task_name = task_name
        self.loop_count = loop_count

    def run(self):
        """线程执行的耗时任务：使用传入的参数，处理后回传多参数结果"""
        try:
            # 基于传入的loop_count执行循环任务
            for step in range(1, self.loop_count + 1):
                # 模拟耗时操作（如处理数据、调用接口等）
                time.sleep(0.5)
                # 回传中间结果（多参数）
                self.task_result_signal.emit(
                    self.task_name,  # 参数1：任务名
                    step,  # 参数2：当前步数
                    True,  # 参数3：步骤是否成功
                    f"执行第{step}步，累计耗时{step * 0.5}秒"  # 参数4：结果描述
                )
            # 任务完成，回传最终结果
            self.task_result_signal.emit(
                self.task_name,
                self.loop_count,
                True,
                f"✅ 任务[{self.task_name}]执行完成！总计执行{self.loop_count}步"
            )
        except Exception as e:
            # 异常时回传错误信息
            self.task_result_signal.emit(
                self.task_name,
                0,
                False,
                f"❌ 任务[{self.task_name}]执行失败：{str(e)}"
            )


class TextEditThreadParamDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("多线程传参+多参数回传更新TextEdit")
        self.resize(700, 450)

        # 创建中心部件和布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # 1. 传参输入区域（让用户输入要传给子线程的参数）
        param_layout = QHBoxLayout()
        # 任务名称输入框
        param_layout.addWidget(QLabel("任务名称："))
        self.task_name_input = QLineEdit()
        self.task_name_input.setPlaceholderText("请输入任务名称（如：数据处理）")
        self.task_name_input.setText("测试任务")  # 默认值
        param_layout.addWidget(self.task_name_input)

        # 循环次数输入框
        param_layout.addWidget(QLabel("循环次数："))
        self.loop_count_input = QLineEdit()
        self.loop_count_input.setPlaceholderText("请输入数字（如：5）")
        self.loop_count_input.setText("8")  # 默认值
        param_layout.addWidget(self.loop_count_input)

        # 启动线程按钮
        start_btn = QPushButton("启动带参任务（跨线程）")
        start_btn.clicked.connect(self.start_work_thread)
        param_layout.addWidget(start_btn)
        main_layout.addLayout(param_layout)

        # 2. TextEdit显示区域
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("任务执行日志会显示在这里...")
        self.text_edit.setReadOnly(True)  # 设为只读，避免用户编辑
        main_layout.addWidget(self.text_edit)

    def start_work_thread(self):
        """获取用户输入的参数，启动子线程"""
        # 1. 解析用户输入的参数（做基础校验）
        try:
            task_name = self.task_name_input.text().strip()
            if not task_name:
                self.append_log("⚠️ 任务名称不能为空！", "", 0, False)
                return

            loop_count = int(self.loop_count_input.text().strip())
            if loop_count <= 0 or loop_count > 20:  # 限制循环次数范围
                self.append_log("⚠️ 循环次数需为1-20之间的数字！", "", 0, False)
                return
        except ValueError:
            self.append_log("⚠️ 循环次数必须是有效数字！", "", 0, False)
            return

        # 2. 清空原有日志，显示启动信息
        self.text_edit.clear()
        self.append_log(f"🚀 启动任务：[{task_name}]，循环次数：{loop_count}", "", 0, True)

        # 3. 创建子线程实例，传入参数
        self.thread = WorkThread(task_name=task_name, loop_count=loop_count)
        # 4. 绑定子线程的多参数信号到主线程槽函数
        self.thread.task_result_signal.connect(self.append_log)
        # 5. 启动线程
        self.thread.start()

    def append_log(self, task_name: str, step: int, is_success: bool, desc: str):
        """
        主线程槽函数：接收子线程回传的多参数，格式化显示到TextEdit
        :param task_name: 任务名称（子线程回传参数1）
        :param step: 当前步数（子线程回传参数2）
        :param is_success: 是否成功（子线程回传参数3）
        :param desc: 结果描述（子线程回传参数4）
        """
        # 格式化日志内容（根据是否成功显示不同颜色）
        if is_success:
            log_text = f"[{task_name}] - 第{step}步 | {desc}"
        else:
            log_text = f"[{task_name}] - 错误 | {desc}"

        # 追加到TextEdit，并设置颜色（可选）
        self.text_edit.append(log_text)
        # 自动滚动到最新行
        self.text_edit.verticalScrollBar().setValue(
            self.text_edit.verticalScrollBar().maximum()
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextEditThreadParamDemo()
    window.show()
    sys.exit(app.exec())
