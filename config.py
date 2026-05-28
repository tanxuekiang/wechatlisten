# config.py
CHECK_INTERVAL = 0.5
CLICK_DELAY = 1.0

CLICK_OFFSET_CONFIG={
    "1宫格":(-55,0),
    "2宫格":(-50,0),
    "3宫格":(-45,0),
    "4宫格":(-40,0),
    "9宫格":(-35,0),
}


CLICK_OFFSET_X = -55
CLICK_OFFSET_Y = 0

RED_LOWER = (0, 100, 140)
RED_UPPER = (10, 255, 255)
MIN_DOT_AREA = 20
MAX_DOT_AREA = 300

SAVE_FILE = "聊天记录.txt"

CHAT_REGION = None
GROUP_REGION = None


# 控制开关
RUNNING = False
PAUSED = False
# config.py 末尾添加
LAST_PROCESSED_DOT = None  # 标记最后处理过的红点，避免重复