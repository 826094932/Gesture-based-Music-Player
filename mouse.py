import cv2 as cv
import autopy
import numpy as np
from fingersVector import fingersUp,vectorSize
import pyautogui
import cvzone

pyautogui.FAILSAFE =False
pyautogui.PAUSE = 0.5

# 获取屏幕尺寸
wScr,hScr=autopy.screen.size()
# 设置鼠标坐标平滑值
clocX,clocY=0,0
plocX,plocY=0,0
smooth=9
frameR=100
def aiMouse(frame,landmarks):
    wCap, hCap = 1180, 640
    global plocX,plocY

    fingersUP = fingersUp(landmarks)  # 判断手指向上
    finger8 = landmarks[8]  # 食指指尖
    if fingersUP[1] == 1 and fingersUP[2] == 0:  # 食指向上
        mouseX = np.interp(finger8[0], (frameR, wCap - frameR+40), (0, wScr))
        mouseY = np.interp(finger8[1], (frameR, hCap - int(frameR)), (0, hScr))


        # 鼠标坐标
        clocX = plocX + (mouseX - plocX) / smooth
        clocY = plocY + (mouseY - plocY) / smooth

        autopy.mouse.move(clocX, clocY)  # 移动鼠标

        cv.circle(frame, (finger8[0], finger8[1]), 15, (0, 0, 0), -1)  # 画出食指指尖
        plocX, plocY = clocX, clocY

    if fingersUP[1] == 1 and fingersUP[2] == 1:  # 点击
        cv.circle(frame, (finger8[0], finger8[1]), 15, (255, 0, 255), -1)
        cv.circle(frame, (finger8[0], finger8[1]), 15, (0, 0, 255), -1)
        autopy.mouse.click()  # 点击鼠标

