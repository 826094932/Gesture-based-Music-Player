import os
import re
import time
import cv2 as cv
from PySide2 import QtWidgets, QtGui
from PySide2.QtCore import Qt
from PySide2.QtWidgets import QApplication, QMessageBox, QTableWidgetItem, QHeaderView
from PySide2.QtUiTools import QUiLoader
from hand import handLandmarks
from music import musicPlay
from gesture import gestureRecognition,staticGestureRec
from mouse import aiMouse
import threading

class Stats():

    def __init__(self):
        #登入
        self.ui = QUiLoader().load('login.ui')
        self.ui.login_btn.clicked.connect(self.login)
        self.ui.cancel_btn.clicked.connect(self.closeWin)
        self.cameraStart()

        # 加载菜单UI界面
        self.menu = QUiLoader().load('menu.ui')
    def login(self):
        # 获取键盘输入的账号密码
        username = self.ui.account_lineEdit.text()
        password = self.ui.password_lineEdit.text()
        #控制节面
        if username == 'sxy' and password == '021231':
            self.ui.close()
            self.menu.show()
            self.menuFunc()
            self.menuMusic()
            self.playVideoFile()
        else:
            QMessageBox.critical(
                self.ui,
                '登录',
                'Fail try agian！')

    def closeWin(self):
        self.ui.close()
        # exit(0)

    def menuFunc(self):
        hand = [' 1', '2', ' 3', ' 012', ' 01', ' 4', ' 5', ' 666']
        func = ['start', 'continue', 'pause', 'front', 'next', 'up', 'down', 'pass']
        model = self.menu.funcTable
        # 设置行列
        model.setColumnCount(2)
        model.setRowCount(8)
        # 设置表头
        model.setHorizontalHeaderLabels(['手势', '功能'])
        # 添加数据
        for i in range(len(hand)):
            model.setItem(i, 0, QTableWidgetItem(hand[i]))
        for i in range(len(func)):
            model.setItem(i, 1, QTableWidgetItem(func[i]))

        # 居中
        for i in range(model.rowCount()):
            for j in range(model.columnCount()):
                if model.item(i, j):
                    model.item(i, j).setTextAlignment(Qt.AlignCenter)
        #list 操作 手势
        model.horizontalHeader().setStretchLastSection(True)
        model.verticalHeader().setStretchLastSection(True)
        model.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        model.verticalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def menuMusic(self):
        abs_path = os.path.abspath("..")
        path = r"music" + r"\\"[-1]
        # 遍历文件夹
        names = os.listdir(path)
        musics=[]
        for name in range(len(names)):
            music=re.sub('.mp3', '', names[name])
            musics.append(music)

        model = self.menu.musicTable

        # 设置行列
        model.setColumnCount(1)
        model.setRowCount(len(names))
        # 设置表头
        model.setHorizontalHeaderLabels(['歌单'])
        # 添加数据
        for i in range(len(musics)):
            model.setItem(i, 0, QTableWidgetItem(musics[i]))

        #list 音乐
        model.horizontalHeader().setStretchLastSection(True)
        model.verticalHeader().setStretchLastSection(True)
        model.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        model.verticalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def playVideoFile(self):  # 播放影片

        # fps统计
        cTime = 0
        pTime = 0
        wCap, hCap = 640, 480
        # wCap, hCap = 1280, 720
        video = cv.VideoCapture(0, cv.CAP_DSHOW)
        video.set(3, wCap)
        video.set(4, hCap)

        # 帧差重心
        preCenter = [wCap / 2, hCap / 2]
        curCenter = [0, 0]
        preCommand = 0

        while True:
            ret, frame = video.read()
            frame = cv.flip(frame, 1)
            if ret:
                # 手部关键点检测
                landmarks = handLandmarks(frame)
                if not isinstance(landmarks, str):
                    # 手势命令识别
                    curCenter, command = gestureRecognition(frame, landmarks, preCenter)
                    preCenter = curCenter

                    # 控制音乐播放器
                    if (command != preCommand or command in [2, 3, 7, 8]):
                        musicName= musicPlay(command)
                        if musicName is not None:
                            self.menu.musicBrowser.setText(musicName)
                        preCommand = command
                # 帧率
                cTime = time.time()  # 现在的时间
                fps = 1 / (cTime - pTime)
                pTime = cTime
                cv.putText(frame, str(int(fps)), (20, 50), cv.FONT_HERSHEY_COMPLEX_SMALL, 2, (0, 0, 255), thickness=2)

                # 可视化 摄像头
                QtImgBuf = cv.cvtColor(frame, cv.COLOR_BGR2BGRA)
                QtImg = QtGui.QImage(QtImgBuf.data, QtImgBuf.shape[1], QtImgBuf.shape[0], QtGui.QImage.Format_RGB32)
                self.menu.ImgDisp.setPixmap(QtGui.QPixmap.fromImage(QtImg))  # 在ImgDisp显示图像
                size = QtImg.size()
                self.menu.ImgDisp.resize(size)  # 根据帧大小调整标签大小
                self.menu.ImgDisp.show()  # 刷新界面
                cv.waitKey(1)
        video.release()

    def gestureCamera(self):

        # fps统计
        cTime = 0
        pTime = 0

        # 摄像头
        wCap, hCap = 1100, 320
        #url = "rtsp://admin:admin@10.39.133.135:8554/live"
        video = cv.VideoCapture(0)
        video.set(3, wCap)
        video.set(4, hCap)

        while True:
            ret, frame = video.read()
            frame = cv.flip(frame, 1)
            if ret:
                # 手部关键点检测
                landmarks = handLandmarks(frame)
                if not isinstance(landmarks, str):

                    # 手势命令识别
                    command = staticGestureRec(landmarks)
                    if command == 5:
                        break
                    # 虚拟鼠标
                    aiMouse(frame, landmarks=landmarks)

            # 帧率统计
            cTime = time.time()  # 现在的时间
            fps = 1 / (cTime - pTime)
            pTime = cTime
            cv.putText(frame, str(int(fps)), (20, 50), cv.FONT_HERSHEY_COMPLEX_SMALL, 2, (0, 0, 255), thickness=2)

            #在qt界面显示视频流
            QtImgBuf = cv.cvtColor(frame, cv.COLOR_BGR2BGRA)
            QtImg = QtGui.QImage(QtImgBuf.data, QtImgBuf.shape[1], QtImgBuf.shape[0], QtGui.QImage.Format_RGB32)
            self.ui.framelabel.setPixmap(QtGui.QPixmap.fromImage(QtImg))
            size = QtImg.size()
            self.ui.framelabel.resize(size)
            self.ui.framelabel.show()
            cv.waitKey(1)

    def cameraStart(self):#多线程启动
        tid=threading.Thread(target=self.gestureCamera)
        tid.start()




def logIn():
    app = QApplication([])
    app.setStyle('Fusion')
    stats = Stats()
    stats.ui.show()
    app.exec_()
    # return stats.login()
logIn()
