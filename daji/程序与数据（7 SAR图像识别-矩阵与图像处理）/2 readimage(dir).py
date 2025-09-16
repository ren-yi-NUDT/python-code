import cv2
import os
import numpy as np

# 根据文件名，以灰度格式读入图片，返回一维向量（ndarray）
def img2vector(imgfilename):
    img = cv2.imread(imgfilename, cv2.IMREAD_GRAYSCALE )
    rows, columns = img.shape
    img = img.reshape(rows*columns)
    return img

# 根据t-72主战坦克训练集的目录，获得该目录下所有（图像）文件名
t_72_training_dir = "SAR_ATR\\training\\T-72"
imgfiles = os.listdir(t_72_training_dir)

# 初始化图像数据矩阵（N行，128*128列）
N = len(imgfiles)
trainingmatrix = np.zeros((N, 128*128)) # 每个训练图像对应一行所有像素值

# 将目录下所有图像文件读入数据矩阵
for i in range(N):
    # 图像不在当前目录，因此需要加上目录前缀
    imgfilewithdir = t_72_training_dir + "\\" + imgfiles[i]
    v = img2vector(imgfilewithdir)
    trainingmatrix[i] = v

print(trainingmatrix.shape)
