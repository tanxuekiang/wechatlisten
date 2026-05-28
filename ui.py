# ui.py
import sys
import threading
import time
import pyautogui
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
import config
from config import *
from core import get_region_by_mouse, get_chat_region_by_mouse, find_red_dots,go_back_to_group_list
from operation import copy_chat_messages


class LogRedirect:
    def __init__(self, widget):
        self.widget = widget

    def write(self, msg):
        if msg.strip():
            self.widget.append(msg.strip())


def monitor_loop():
    sys.stdout = LogRedirect(window.log_box)
    go_back_to_group_list()
    print("🚀 启动监控")
    GROUP_REGION = get_region_by_mouse()
    CHAT_REGION = get_chat_region_by_mouse()

    import config
    config.GROUP_REGION = GROUP_REGION
    config.CHAT_REGION = CHAT_REGION

    print(f"✅ 群区域：{GROUP_REGION}")
    print(f"✅ 聊天区域：{CHAT_REGION}")
    print("🔍 监听中...")

    while RUNNING:
        if PAUSED:
            time.sleep(0.2)
            continue

        dots = find_red_dots(GROUP_REGION)
        if dots:
            tx, ty = dots[0]
            # ========== 新增：判断是否是已处理过的红点 ==========
            if (tx, ty) == config.LAST_PROCESSED_DOT:
                time.sleep(CHECK_INTERVAL)
                continue

            print("✅ 发现红点")
            pyautogui.moveTo(tx, ty, 0.15)
            pyautogui.click()  # 第一次
            time.sleep(0.3)
            pyautogui.click()  # 第二次（最小改动）
            time.sleep(1.2)
            copy_chat_messages()

            # ========== 新增：标记为已处理 ==========
            config.LAST_PROCESSED_DOT = (tx, ty)

            time.sleep(CLICK_DELAY)
        time.sleep(CHECK_INTERVAL)


class RightUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("微信监控")
        self.setFixedSize(320, 550)
        self.move_to_right()
        self.init_ui()

    def move_to_right(self):
        sg = QApplication.primaryScreen().availableGeometry()
        self.move(sg.width() - self.width(), 100)

    def init_ui(self):
        layout = QVBoxLayout()

        self.btn_start = QPushButton("▶ 开始监控")
        self.btn_pause = QPushButton("⏸ 暂停监控")
        self.btn_stop = QPushButton("⏹ 停止监控")
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)

        layout.addWidget(self.btn_start)
        layout.addWidget(self.btn_pause)
        layout.addWidget(self.btn_stop)
        layout.addWidget(self.log_box)
        self.setLayout(layout)

        self.btn_start.clicked.connect(self.start)
        self.btn_pause.clicked.connect(self.pause)
        self.btn_stop.clicked.connect(self.stop)

    def start(self):
        global RUNNING, PAUSED
        RUNNING = True
        PAUSED = False
        # ========== 新增：启动时重置已处理标记 ==========
        config.LAST_PROCESSED_DOT = None
        threading.Thread(target=monitor_loop, daemon=True).start()
        self.log_box.append("▶ 已开始")

    def pause(self):
        global PAUSED
        PAUSED = not PAUSED
        self.log_box.append("⏸ 已暂停" if PAUSED else "▶ 已继续")

    def stop(self):
        global RUNNING
        RUNNING = False
        self.log_box.append("🛑 已停止")


def start_ui():
    global window
    app = QApplication(sys.argv)
    window = RightUI()
    window.show()
    app.exec()