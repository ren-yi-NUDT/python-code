# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
import urllib.request as req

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

# 将处理后的数据打印出来看一看：
for i in range(N):
    print(times[i], '(', latitude[i],',', longitude[i],')' , magnitude[i])
