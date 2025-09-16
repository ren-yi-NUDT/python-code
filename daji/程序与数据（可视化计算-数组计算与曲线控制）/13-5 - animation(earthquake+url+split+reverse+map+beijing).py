# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
import urllib.request as req
from mpl_toolkits.basemap import Basemap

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

fig= plt.figure(figsize = [12, 6])
# 创建地图：
map = Basemap(projection='robin', lon_0=0, resolution='c')    #设定了投影方法，球形的地球表面投影到平面地图
# 绘制地图（元素）：
map.drawcoastlines(linewidth=0.25)  #绘制海岸线
map.drawcountries(linewidth=0.25)   #绘制国界线
map.drawmapboundary(fill_color=(0.8, 0.95, 1.0))  #画出地图边界，并填充背景（海洋，陆地在此之上）
map.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0) #填充大陆

# 北京的纬度和经度
latitudeBeijing = 39.91
longitudeBeijing = 116.39
# 将经纬度转换为图像中的位置（注意参数分别是经度、纬度）
x, y = map(longitudeBeijing, latitudeBeijing)
# 绘制圈中点的首都符号：
map.scatter(x, y, s = 10, marker='o', color='r')  # 实心红点
map.scatter(x, y, s = 60, marker='o', color='None', edgecolor='r')  # 空心红圈
# 标记汉字“北京”字样
plt.text(x+250000, y-100000, '北京', color = 'b', fontsize=10)  # 注意地图上x，y增量跨度很大

plt.show()
