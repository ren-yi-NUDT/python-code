'''
请在平面坐标系中画出函数  的曲线图形，其中。
'''
import numpy as np
from matplotlib import pyplot as plt
def f(x):
    return x**2*np.exp(-0.5*x)*np.sin(x-np.pi/3)

X=np.linspace(0,4*np.pi,1000)
Y=f(X)
plt.plot(X,Y)
plt.show()
