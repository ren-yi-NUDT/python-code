# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']

fp = open(u'12 网民上网时间分布报告_2015.02-2017.01.csv', 'r')
dataLines = fp.readlines()[2:26]
zones = [line.split(',')[0].strip('"')[0:5] for line in dataLines]
onlineTime = [float(line.split(',')[1].strip('"%')) for line in dataLines]
valueText = [line.split(',')[1].strip('"%') for line in dataLines]

ax = plt.subplot(111, projection = 'polar')

N = len(zones)
theta = np.arange(0.0, 2*np.pi, 2*np.pi/N)
radii = onlineTime
width = (2*np.pi/N*0.9)
bars = plt.bar(theta, onlineTime, width=width, bottom=0.0)

for r,bar in zip(onlineTime, bars):
    bar.set_facecolor( plt.cm.jet(r/10.))
    bar.set_alpha(0.5)

plt.thetagrids([i*360/24 for i in range(N)])

ax.set_xticklabels(zones)
ax.set_yticklabels([])
plt.show()
