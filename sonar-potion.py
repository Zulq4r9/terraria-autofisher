import pyautogui
import mss
import numpy as np
import cv2
import easyocr
import time
import re
# import pygetwindow as gw
# import pytesseract
# from PIL import Image

reader = easyocr.Reader(['en'], gpu=True)
Target = r"Crate$"
#Target = r'\b\w*Crate\w*\b'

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
            if re.search(Target, detected_text) :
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