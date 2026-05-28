# core.py
import pyautogui
import cv2
import numpy as np
import time
from config import *

# ========== 【只加这一个小函数】 ==========
def go_back_to_group_list():
    """监控开始前，先返回一次左侧群聊列表"""
    from config import GROUP_REGION
    if GROUP_REGION:
        gx, gy, gw, gh = GROUP_REGION
        pyautogui.moveTo(gx, gy, duration=0.2)
        pyautogui.click()  # 第一次

def get_region_by_mouse():
    print("=" * 50)
    print("第一步：鼠标移到【群聊列表左上角】，等待5秒")
    time.sleep(5)
    x1, y1 = pyautogui.position()
    print(f"左上角：{x1}, {y1}")

    print("\n第二步：鼠标移到【群聊列表右下角】，等待5秒")
    time.sleep(5)
    x2, y2 = pyautogui.position()
    print(f"右下角：{x2}, {y2}")

    left = min(x1, x2)
    top = min(y1, y2)
    width = abs(x2 - x1)
    height = abs(y2 - y1)
    return (left, top, width, height)

def get_chat_region_by_mouse():
    print("=" * 50)
    print("第一步：鼠标移到【聊天记录左上角】，等待5秒")
    time.sleep(5)
    x1, y1 = pyautogui.position()
    print(f"左上角：{x1}, {y1}")

    print("\n第二步：鼠标移到【聊天记录右下角】，等待5秒")
    time.sleep(5)
    x2, y2 = pyautogui.position()
    print(f"右下角：{x2}, {y2}")

    left = min(x1, x2)
    top = min(y1, y2)
    width = abs(x2 - x1)
    height = abs(y2 - y1)
    return (left, top, width, height)

def find_red_dots(region):
    x, y, w, h = region
    screenshot = pyautogui.screenshot(region=region)
    img = np.array(screenshot)
    img_bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array(RED_LOWER), np.array(RED_UPPER))

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    dots = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if MIN_DOT_AREA < area < MAX_DOT_AREA:
            M = cv2.moments(cnt)
            if M["m00"] == 0:
                continue
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            click_x = x + cx + CLICK_OFFSET_X
            click_y = y + cy + CLICK_OFFSET_Y
            dots.append((click_x, click_y))
    return dots