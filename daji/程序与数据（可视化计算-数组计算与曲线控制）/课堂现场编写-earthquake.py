
import urllib.request as req
import numpy as np

##url = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.csv'
##
##webpage = req.urlopen(url)
##
##data = webpage.read()

infile = open('earthquake.csv', 'r', \
              encoding='gbk', errors='ignore')
data = infile.readlines()
infile.close()

lines = data

lines = lines[1:-1]

N = len(lines)

time = np.zeros(N, dtype='<U32')
latitude = np.zeros(N)
longitude = np.zeros(N)
magnitude = np.zeros(N)

for i in range(N):
    linedata = lines[i].split(',')
    time[i] = linedata[0]
    latitude[i] = linedata[1]
    longitude[i] = float(linedata[2])
    # depth = linedata[3]
    magnitude[i] = float(linedata[4])
    
time = time[::-1]
latitude = latitude[::-1]
longitude = longitude[::-1]
magnitude = magnitude[::-1]

for i in range(N):
    print(time[i], latitude[i], magnitude[i])

