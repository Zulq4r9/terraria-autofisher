from csv import reader

import easyocr
import pyautogui
import mss
import numpy as np
import cv2
import pygetwindow as gw
import time
import threading

prev_mean = 0
reader = easyocr.Reader(['en'], gpu=True)

with mss.mss() as sct:
    while True:
        mouse_pos = pyautogui.position()
        monitor = {
            "top": mouse_pos.y - 100,
            "left": mouse_pos.x - 100,
            "width": 200,
            "height": 70}

        img_raw = sct.grab(monitor)
        img = np.array(img_raw)
        bgr_img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        grey_img = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2GRAY)
        img_resize = cv2.resize(grey_img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        
        cv2.imshow("BGR Image", bgr_img)
        cv2.imshow("Grey Image", grey_img)
        cv2.imshow("OCR view", img_resize)

        result = reader.readtext(img_resize, detail=0)
        if result:
            detected_text = result[0]
            print(detected_text)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
cv2.destroyAllWindows()