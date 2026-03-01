import pyautogui
import mss
import numpy as np
import cv2
import pygetwindow as gw
import time

# This will find "Terraria: Journey's End" or "Terraria v1.4.4" automatically
titles = gw.getWindowsWithTitle('Terraria')

if titles:
    game_win = titles[0]
    game_win.activate()
    print(f"Found window: {game_win.title}")
else:
    print("Game not found.")

time.sleep(2)

# Grab specific region
with mss.mss() as sct:
    monitor = {"top": 0, "left": 0, "width": 800, "height": 600}
    sct_img = sct.grab(monitor)
    img = np.array(sct_img)
    cv2.imshow("Capture", img)
    cv2.waitKey(0)