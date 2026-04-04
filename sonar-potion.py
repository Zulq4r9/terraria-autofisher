import pyautogui
import mss
import numpy as np
import cv2
import easyocr
import time
import re
import threading

reader = easyocr.Reader(['en'], gpu=True)
TARGET = r"Crate$"
TARGET2 = r"Oyster$"
TARGET3 = r"(?i)Fish$"

#drink potion automaticlly
def drinking_potion():
    while True:
        pyautogui.keyDown("b")
        print("[Buffs reactivated]")
        time.sleep(0.1)
        pyautogui.keyUp("b")
        time.sleep(300)

thread1 = threading.Thread(target=drinking_potion)
thread1.start()

prev_mean = 0
with mss.mss() as sct:
    while True:
        mouse_pos = pyautogui.position()
        monitor = {
            "top": mouse_pos.y - 90,
            "left": mouse_pos.x - 100,
            "width": 200,
            "height": 50}

        img_raw = sct.grab(monitor)
        img = np.array(img_raw)
        bgr_img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        grey_img = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2GRAY)
        img_resize = cv2.resize(grey_img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        cv2.imshow("OCR view", img_resize)

        result = reader.readtext(img_resize, detail=0)

        if result:
            detected_text = result[0]
            print(f"Item Detected: {detected_text}")
            if re.search(TARGET, detected_text):
                print("pull")
                time.sleep(0.2)
                # collect fish
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()

                time.sleep(1)

                #Throw fishing bobber
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()
            
            # Biome specific item, change it base on biome or comment it if not using it
            elif re.search(TARGET2, detected_text):
                print("pull")
                time.sleep(0.2)
                # collect fish
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()

                time.sleep(1)

                #Throw fishing bobber
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()
            
            elif re.search(TARGET3, detected_text):
                print("pull")
                time.sleep(0.2)
                # collect fish
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()

                time.sleep(1)

                #Throw fishing bobber
                pyautogui.mouseDown()
                time.sleep(0.05)
                pyautogui.mouseUp()

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            
cv2.destroyAllWindows()