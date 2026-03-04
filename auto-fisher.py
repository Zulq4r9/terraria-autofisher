import pyautogui
import mss
import numpy as np
import cv2
import pygetwindow as gw
import time

prev_mean = 0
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
        
        current_mean = np.mean(grey_img)
        difference_mean = np.abs(np.mean(grey_img) - prev_mean)
        prev_mean = current_mean

        # cv2.imshow("RGB", img)
        cv2.imshow("Grey Scale", grey_img)

        if difference_mean < 0.04:
            print("no fish")
        else:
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

            time.sleep(2)
            img_raw = sct.grab(monitor)
            img = np.array(img_raw)
            bgr_img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            grey_img = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2GRAY)
            
            current_mean = np.mean(grey_img)
            difference_mean = np.abs(np.mean(grey_img) - prev_mean)
            prev_mean = current_mean
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
cv2.destroyAllWindows()