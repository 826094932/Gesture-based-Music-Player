import math
def vectorSize(p1,p2):
    return math.sqrt((p1[0]-p2[0])**2+(p1[1]-p2[1])**2)
def vectorAngle(p1,p2,p3):
    b = math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)
    c = math.sqrt((p2[0] - p3[0]) ** 2 + (p2[1] - p3[1]) ** 2)
    a = math.sqrt((p3[0] - p1[0]) ** 2 + (p3[1] - p1[1]) ** 2)
    if ((2 * b * c)>1e-10):
        angle = math.acos(((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
    return math.degrees(angle)

# 由坐标点构造向量
def mkVector(p1,p2):
    return [(p1[0]-p2[0]),(p1[1]-p2[1])]

# 判断手指是否张开
def fingersUp(landmarks):
    fingers=[]
    # 大指
    if vectorAngle(landmarks[0],landmarks[3],landmarks[4])>130:
        fingers.append(1)
    else:
        fingers.append(0)

    # 食指
    if vectorSize(landmarks[0],landmarks[8])>vectorSize(landmarks[0],landmarks[6]):
        fingers.append(1)
    else:
        fingers.append(0)

    # 中指
    if vectorSize(landmarks[0],landmarks[12])>vectorSize(landmarks[0],landmarks[10]):
        fingers.append(1)
    else:
        fingers.append(0)

     # 无名指
    if vectorSize(landmarks[0],landmarks[16])>vectorSize(landmarks[0],landmarks[14]):
        fingers.append(1)
    else:
        fingers.append(0)

     # 小手指
    if vectorSize(landmarks[0],landmarks[20])>vectorSize(landmarks[0],landmarks[18]):
        fingers.append(1)
    else:
        fingers.append(0)

    return fingers