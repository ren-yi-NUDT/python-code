# -*- coding: cp936 -*-
import matplotlib.pyplot as plt
from math import sin, cos, radians

x = range(0, 360)
y1 = [sin(radians(e)) for e in x]
y2 = [cos(radians(e)) for e in x]

plt.plot(x, y1, 'b-')
plt.plot(x, y2, 'r--')
# plt.legend(['sin(x)', 'cos(x)'])  #缺省在右上角，会遮挡曲线
plt.legend(['sin(x)', 'cos(x)'], loc='upper center')    #设置图例（上部居中）
plt.xlabel('x') #设置x轴文字标记
plt.ylabel('sin/cos')   #设置y轴文字标记
plt.axis([0, 360, -1.0, 1.0]) #设置坐标范围
plt.grid('on') #显示网格
plt.show()
