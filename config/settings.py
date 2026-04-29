# -*- coding: utf-8 -*-
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
GAME_TITLE = "节奏大师 - 简化版"

PERFECT_SCORE = 100
GOOD_SCORE = 50
MISS_SCORE = 0

PERFECT_RANGE = 30
GOOD_RANGE = 80
MISS_RANGE = 120

COMBO_MULTIPLIER = 0.01

LANE_COUNT = 4
LANE_WIDTH = 120
LANE_START_X = (SCREEN_WIDTH - LANE_COUNT * LANE_WIDTH) // 2
LANES = [LANE_START_X + i * LANE_WIDTH for i in range(LANE_COUNT)]

NOTE_WIDTH = 100
NOTE_HEIGHT = 50
NOTE_SPEED = 5

JUDGMENT_LINE_Y = SCREEN_HEIGHT - 100

KEYS = [100, 102, 106, 107]
KEY_LABELS = ["D", "F", "J", "K"]

COLORS = {
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "perfect": (255, 215, 0),
    "good": (0, 255, 127),
    "miss": (255, 69, 0),
    "combo": (255, 105, 180),
    "lane": (50, 50, 50),
    "lane_active": (100, 100, 100),
    "button": (70, 130, 180),
    "button_hover": (100, 160, 210),
    "button_text": (255, 255, 255),
    "judgment_line": (255, 215, 0)
}

SONGS = [
    {
        "id": 1,
        "name": "节奏练习曲",
        "artist": "游戏内置",
        "bpm": 120,
        "duration": 60,
        "difficulty": "简单"
    },
    {
        "id": 2,
        "name": "快速节拍",
        "artist": "游戏内置",
        "bpm": 160,
        "duration": 45,
        "difficulty": "中等"
    },
    {
        "id": 3,
        "name": "极限挑战",
        "artist": "游戏内置",
        "bpm": 200,
        "duration": 50,
        "difficulty": "困难"
    }
]

FONT_SIZE = {
    "title": 48,
    "subtitle": 36,
    "normal": 24,
    "small": 18,
    "judgment": 32
}
