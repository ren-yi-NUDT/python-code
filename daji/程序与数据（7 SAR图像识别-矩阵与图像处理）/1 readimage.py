import cv2

# 根据文件名，以灰度格式读入图片，返回一维向量（ndarray）
def img2vector(imgfilename):
    img = cv2.imread(imgfilename, cv2.IMREAD_GRAYSCALE )
    rows, columns = img.shape
    img = img.reshape(rows*columns)
    return img

img = img2vector('t-72-1.jpg')
print(img.shape)
print(img)
