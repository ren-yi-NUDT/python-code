import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
import urllib.request as req

# 从网络获取数据：
# 地震数据汇总地址：
# -> http://earthquake.usgs.gov/earthquakes/feed/v1.0/csv.php
feed = "http://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/"
# 过去30天强度大于4.5的地震数据文件：
url = feed + "4.5_month.csv"
wfp = req.urlopen(url)
data = wfp.read()

### 如果没有网络的话，直接从当前目录的文件中读取数据
##data = open('13 4.5_month.csv', 'r').read()

# 将获取的数据打印出来看一看：
print(data[:500])
