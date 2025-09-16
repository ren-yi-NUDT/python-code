

import numpy as np
import matplotlib.pyplot as plt
import time
import random
from mpl_toolkits.basemap import Basemap
from  matplotlib.animation import FuncAnimation

fig = plt.figure(figsize = [12, 6])

# 子图1：左边，两条曲线，水平方向sin，垂直方向cos
plt.subplot(121) # 把画布看成1行*2列，这样就可以画2个图，画在1的位置
scope = np.arange(-5 * np.pi, 5*np.pi, 0.1)
line_sin = plt.plot(scope, np.sin(scope))
line_cos = plt.plot(np.cos(scope), scope)

# 子图2：右上角，柱状图
ax2 = plt.subplot(222) # 把画布看成2行*2列，这样就可以画4个图，画在2的位置
x2 = range(1,11)
height2 = [0 for e in x2]
bar = ax2.bar(x2, height2)
ax2.axis([0,12, 0, 11])

# 子图3：右下角，高斯曲线
ax3 = plt.subplot(224) # 把画布看成2行*2列，这样就可以画4个图，画在4的位置
x3 = np.arange(-3,3, 0.1)
y3 = [np.e**(-x**2) for x in x3]
gauss = ax3.plot(x3, y3)

# 动画更新函数
def update(frame): # frame是刷新到第几帧
    global scope, x2, x3, lin_sin, line_cos, bar, gauss # 申明用到的这几个变量是全局变量
    line_sin[0].set_data(scope, np.sin(scope+frame/40*np.pi))  #修改左边水平方向的sin数据
    line_cos[0].set_data(np.cos(scope+frame/20*np.pi)*scope, scope) # 修改左边垂直方向的cos数据
    for i in range(len(x2)):
        bar.patches[i].set_height(random.randint(1,10)) # 修改右上角的柱状图的高度，1-10之间随机生成的整数
    gauss[0].set_data(x3, [(frame%20/20)*np.e**((-x**2)) for x in x3]) #修改右下角的高斯曲线的y值
    gauss[0].set_c((frame%20/20, 0, 0))   # 修改右下角的高斯曲线的颜色

ani = FuncAnimation(fig, update, interval=50)  # 更新时间为100个千分之一秒
plt.show()
