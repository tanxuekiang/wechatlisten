import pyautogui
import time
import pyperclip
from config import *

last_content = ""


def save_to_text(content):
    try:
        with open(SAVE_FILE, "a", encoding="utf-8") as f:
            f.write("=" * 50 + "\n")
            f.write(time.strftime("%Y-%m-%d %H:%M:%S") + "\n")
            f.write("=" * 50 + "\n")
            f.write(content + "\n\n\n")
        print(f"✅ 聊天记录已保存到：{SAVE_FILE}")
    except Exception as e:
        print(f"❌ 保存文本失败：{e}")


def copy_chat_messages():
    global last_content

    try:
        global CHAT_REGION
        from config import CHAT_REGION
        if CHAT_REGION is None: return print("❌ 未设置聊天区域！")

        x, y, w, h = CHAT_REGION

        start_x = x + w - 15
        start_y = y + h - 12
        end_x = x + 12
        end_y = y + 12

        print("▶ 从【最后一个字符】开始向上拖动选中...")

        pyautogui.moveTo(start_x, start_y, duration=0.2)
        time.sleep(0.2)
        pyautogui.mouseDown(button='left')
        time.sleep(0.2)
        pyautogui.moveTo(end_x, end_y, duration=10)
        time.sleep(3)
        pyautogui.mouseUp(button='left')
        time.sleep(0.3)

        pyautogui.hotkey("ctrl", "c")
        time.sleep(0.4)
        chat_text = pyperclip.paste().strip()

        if chat_text == last_content:
            print("⚠️ 内容重复，不保存，向上滑动...")
            pyautogui.moveTo(x + w // 2, y + 300, duration=0.2)
            pyautogui.mouseDown()
            pyautogui.moveTo(x + w // 2, y + 100, duration=0.6)
            pyautogui.mouseUp()
            time.sleep(1)
            return ""

        last_content = chat_text

        print("\n" + "=" * 60)
        print("✅ 成功选中聊天记录")
        print(f"📝 长度：{len(chat_text)}")
        print("=" * 60)

        save_to_text(chat_text)

        # ========== 【最小改动】精准返回左侧列表 ==========
        print("🔙 返回群聊列表继续监控...")
        from config import GROUP_REGION
        if GROUP_REGION:
            gx, gy, gw, gh = GROUP_REGION
            pyautogui.moveTo(gx + 20, gy + 20, duration=0.2)
            pyautogui.click()  # 第一次
            time.sleep(0.2)
            pyautogui.click()  # 第二次
        time.sleep(CLICK_DELAY)

        return chat_text

    except Exception as e:
        print("❌ 复制失败：", e)
        return ""