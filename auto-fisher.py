import pyautogui
import mss
import numpy as np
import cv2
import pygetwindow as gw
import time
import pygetwindow

prev_mean = 0

with mss.mss() as sct:
    while True:
        mouse_pos = pyautogui.position()
        monitor = {"top": mouse_pos.y - 100,
                   "left": mouse_pos.x - 100,
                   "width": 200,
                   "height": 200}

        img = sct.grab(monitor)
        img = np.array(img)
        grey_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        difference_mean = np.abs(np.mean(grey_img) - prev_mean)
        prev_mean = np.mean(grey_img)

        cv2.imshow("RGB", img)
        cv2.imshow("Grey Scale", grey_img)

        if difference_mean < 0.1:
            print(difference_mean)
            print("pull")
        else:
            print("no fish")

        if cv2.waitKey(1) & 0xff == ord('q'):
            break

cv2.destroyAllWindows()