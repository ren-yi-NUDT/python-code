import cv2
import os
import numpy as np

# 根据文件名，以灰度格式读入图片，返回一维向量（ndarray）
def img2vector(imgfilename):
    img = cv2.imread(imgfilename, cv2.IMREAD_GRAYSCALE )
    rows, columns = img.shape
    img = img.reshape(rows*columns)
    return img

# 获取指定目录下的所有jpg文件及其类别，返回files, classes
def fetchJPGFiles(directory):
    files = []
    classes = []
    subDirFiles = os.listdir(directory)
    for each in subDirFiles:
        if os.path.isdir(directory+'\\'+each):
            files += fetchJPGFiles(directory+'\\'+each)[0]
            classes += fetchJPGFiles(directory+'\\'+each)[1]
        elif os.path.isfile(directory+'\\'+each) and os.path.splitext(directory+'\\'+each)[1]=='.jpg':
            files.append(directory+'\\'+each)
            classes.append(each[:each.rfind('-')])
    return files, classes

# 计算两个长度相同的向量之间的欧几里得距离（euclidean distance）：
def distance(vector1, vector2):
    diff = vector1-vector2   # 计算差向量
    double_diff = diff**2     # 计算差平方向量
    sum_of_double_diff = double_diff.sum()  # 计算两向量差平方和
    dist = np.sqrt(sum_of_double_diff)
    return dist

# 获取训练目录下的所有JPG文件的向量表示及其类别
trainingDir = 'SAR_ATR\\training'
files, classes = fetchJPGFiles(trainingDir)
vectors = [img2vector(file) for file in files]  # 获取各JPG文件的向量表示

objectVector = img2vector('bmp-2-1.jpg')
distances = [distance(objectVector, vector) for vector in vectors]
print(distances)
