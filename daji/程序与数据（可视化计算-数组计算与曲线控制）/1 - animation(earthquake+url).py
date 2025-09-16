import urllib.request as req

# 从网络获取数据：
feed = "http://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/"
# 近一周强度大于4.5的地震数据文件：
url = feed + "4.5_week.csv"
infile = req.urlopen(url)
data = infile.readlines()

### 没有网络的话，直接从当前目录的文件中读取数据
##data = open('4.5_week.csv', 'r').read()

# 打印获取的数据：
for i in range(len(data)):
    print(data[i])
