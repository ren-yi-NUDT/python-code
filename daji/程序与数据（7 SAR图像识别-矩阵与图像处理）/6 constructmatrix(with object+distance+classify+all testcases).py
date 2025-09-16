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

# 识别目标的类别，返回类别名称
# vectors是训练集所有图像的向量表示，classes是各图像类别
def classify(objectVector, vectors, classes, k):
    # 计算目标图像与训练集中各图像之间的距离：
    distances = [distance(objectVector, vector) for vector in vectors]
    classWithDistance = list(zip(classes, distances))
    classWithDistance.sort(key=lambda pair: pair[1])
    
    # 统计前k个距离最小的匹配对象及其匹配次数
    matches = {} # 用字典方式，便于数据结对
    for i in range(k):  
        matchClass = classWithDistance[i][0]
        matches[matchClass] = matches.get(matchClass,0) + 1  # 找不到则缺省为0
    
    matchInOrder = sorted(matches.items(), key = lambda item: item[1], reverse = True)  # 按照匹配次数从高到底排序，转化为二维列表了
    
    recognized = matchInOrder[0][0]  # 匹配次数最高的类别名称
    return recognized

##objectVector = img2vector('bmp-2-1.jpg')
##recognized = classify(objectVector, vectors, classes, 3)
##print('图像bmp-2-1.jpg目标识别结果为：', recognized)
##
### 通常采用测试用例的方式进行测试
##testcases = ['bmp-2-1.jpg', 'btr-70-1.jpg', 't-72-1.jpg', 't-72-3.jpg', 't-72-25.jpg']
##for img in testcases:
##    imgvector = img2vector(img)
##    recognized = classify(imgvector, vectors, classes, 3)
##    print('图像%12s目标识别结果为：'%img, recognized)

# 获取测试目录下的所有JPG文件的向量表示及其类别
testingDir = 'SAR_ATR\\testing'
testingFiles, testingClasses = fetchJPGFiles(testingDir)
testingVectors = [img2vector(file) for file in testingFiles]  # 获取各JPG文件的向量表示

correct_count = 0
for i in range(len(testingVectors)):
    k = 3
    recognized = classify(testingVectors[i], vectors, classes, k)
    if recognized == testingClasses[i]:
        print('  正确：', recognized)
        correct_count +=1
    else:
        print('不正确：', testingClasses[i], '误识别为', recognized)
print('%d个测试对象判定正确%d个，正确率为：%.1f%%' %(len(testingVectors), correct_count, correct_count/len(testingVectors)*100))

# 绘制正确率柱形图
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
rates = {'BMP-2':84.0, 'BTR-70':86.4, 'T-72':87.9}
x = [0.3, 1, 1.7]
y = [rates['BMP-2'],rates['BTR-70'], rates['T-72']] # 识别正确率（BMP-2, BTR-70, T-72）
plt.bar(x, y, width=0.4, color='b')
xlabels = ['BMP-2', 'BTR-70', 'T-72']
plt.text(0.3+0.12, 84.0+1, rates['BMP-2'], fontsize=16)
plt.text(1+0.12, 86.4+1, rates['BTR-70'], fontsize=16)
plt.text(1.7+0.12, 89.7+1, rates['T-72'], fontsize=16)
plt.xticks([0.5, 1.2, 1.9], xlabels)
plt.title('各种装备的识别正确率（%）')
plt.axis([0,2.3,0,100])
plt.grid('on')
plt.show()
