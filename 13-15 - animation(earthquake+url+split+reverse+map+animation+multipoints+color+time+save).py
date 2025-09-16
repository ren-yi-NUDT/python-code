# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
import urllib.request as req
from mpl_toolkits.basemap import Basemap
from  matplotlib.animation import FuncAnimation
from matplotlib import animation
plt.rcParams['animation.ffmpeg_path'] = 'C:\\ffmpeg\\bin\\ffmpeg.exe'
##plt.rcParams['savefig.bbox'] = 'tight'

### 从网络获取数据：
### 地震数据汇总地址：
### -> http://earthquake.usgs.gov/earthquakes/feed/v1.0/csv.php
##feed = "http://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/"
### 过去30天强度大于4.5的地震数据文件：
##data = req.urlopen(feed + "4.5_month.csv").read()
### 注意Python3读入的网络数据不是字符串，而是bytes，需要转换
##data = data.decode('ascii', 'ignore')  # ignore是忽略非法字符（一般网络上总有一些异常）

# 如果没有网络的话，直接从当前目录的文件中读取数据
data = open('4.5_month.csv', 'r', encoding='gbk', errors='ignore').read()

# 地震数据处理及切分：
data = data.split('\n')[1:-1]
N = len(data)
latitude = np.zeros(N)   #纬度
longitude = np.zeros(N)  #经度
magnitude = np.zeros(N)  #地震强度
times = ['']*N           #发生时间
for i in range(N):
    row = data[i].split(',')
    latitude[i], longitude[i], depth, magnitude[i] = row[1:5] # depth深度赋值后丢弃
    times[i] = row[0][:10]+' ' + row[0][11:19]
# 数据从从近到远的，需要逆序重排
latitude = latitude[::-1]
longitude = longitude[::-1]
magnitude = magnitude[::-1]
times = times[::-1]

fig= plt.figure(figsize = [12, 6], dpi = 150)
ax = plt.subplot(111)
# 创建地图：
map = Basemap(projection='robin', lon_0=0, resolution='c')    #设定了投影方法，球形的地球表面投影到平面地图
# 绘制地图（元素）：
map.drawcoastlines(linewidth=0.25)  #绘制海岸线
map.drawcountries(linewidth=0.25)   #绘制国界线
map.drawmapboundary(fill_color=(0.8, 0.95, 1.0))  #画出地图边界，并填充背景（海洋，陆地在此之上）
map.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0) #填充大陆（注意zorder=0代表先画，即在底层）

scat = map.scatter(0, 0, s = 0, marker='o', color='r')  # 初始点位置设为原点，大小取0（即不可见）
ax.set_xlabel(u"近30天大于4.5级强度的地震（红色大于5.5级）", fontsize=16)
ax.set_title('')

pointlimit = 20  # 图中同时最大允许显示的地震次数，相当于缓存的可见点数
# 经度、纬度、地震强度、点大小的缓冲区：
points = np.zeros(4*pointlimit, dtype=float).reshape(pointlimit, 4) 
maxsize = 300   # 点大小的最大值，累加超过后从头开始
sizestep = 30   # 点大小一次增加的值
# 颜色的缓冲区：
colors = [[0,0,1,1], [1,0,0,1]] # 两种颜色，前一种表示5.5级及以下，后一种表示5.5级以上
pointcolors = np.zeros(8*pointlimit, dtype=float).reshape(pointlimit, 2, 4) #edgecolor, facecolor

# 动画更新函数：
def update(frame):
    recordindex = frame%N   # 计算整体数据集中当前处理行数的下标值，处理完之后从头开始
    pointindex = frame%pointlimit # 计算缓存可见点的下标值，满了后从头开始
    # 所有点的大小均增加一个步长sizeStep
    points[:, 3] = [((size+sizestep)%maxsize if size>0 else 0) for size in points[:, 3]]

    # 将整体数据集中当前处理数据放入缓存（points）
    # 将经纬度投影为地图上的点（map）
    points[pointindex, 0], points[pointindex, 1] = map(longitude[recordindex], latitude[recordindex])
    points[pointindex, 2] = magnitude[recordindex]  # 地震强度
    points[pointindex, 3] = 20  # 点大小初始化
    pointcolors[pointindex, 0, :] = (colors[0] if points[pointindex, 2] < 5.5 else colors[1])  # edgecolor
    pointcolors[pointindex, 1, :] = pointcolors[pointindex, 0, :]*(1,1,1,0.25) # facecolor    

    # 修改散点图的点大小、位置、颜色：
    scat.set(sizes=points[:, 3], offsets=[(points[i, 0],points[i, 1]) for i in range(pointlimit)])
    scat.set(edgecolor=pointcolors[:, 0, :], facecolor=pointcolors[:, 1, :])

    # 修改标题以显示动态时间（当前地震发生时间）：
    ax.set_title(times[recordindex])

ani = FuncAnimation(fig, update, interval=100)  # 更新时间为100个千分之一秒
aniwriter = animation.FFMpegWriter()
ani.save('earthquake.mp4', writer=aniwriter, fps = 20)
plt.show()
