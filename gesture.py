from fingersVector import fingersUp
import cv2 as cv

def staticGestureRec(landmark):
    command = 0
    fingers=fingersUp(landmark)
    if (fingers[0] == 0 and fingers[1] == 1 and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 0): #开始
        command=1

        #up
    if(fingers[0]==0 and fingers[1]==1 and fingers[2]==1 and fingers[3]==1 and fingers[4]==1):
        command=2

    if(fingers[0]==1 and fingers[1]==1 and fingers[2]==1 and fingers[3]==1 and fingers[4]==1):  #down
        command=3


    if (fingers[0] == 0 and fingers[1] == 0 and fingers[2] == 1 and fingers[3] == 1 and fingers[4] == 1):  #stop
        command=4

    if (fingers[0] == 1 and fingers[1] == 0  and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 1): #推出
        command=5

    if (fingers[0] == 0 and fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0):  #继续
        command=6

    if (fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0):
        command=7  #next

    if (fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 0):  #继续
        command=8  #front

    return command

def gestureRecognition(frame,landmarks,preCenter):
    command = staticGestureRec(landmarks)
    curCenter = landmarks[9]
    return curCenter,command