# -*- coding: cp936 -*-
import time
import numpy as np
import math

x=np.linspace(0, 10, 1000001)

start = time.clock()
y1 = np.sin(x)
t1 = time.clock()-start
print('numpy.sin矢量计算耗时：%.4f'%t1, '秒')

start = time.clock()
y2 = [math.sin(e) for e in x]
t2 = time.clock()-start
print(' math.sin标量计算耗时：%.4f'%t2, '秒')

start = time.clock()
y3 = [np.sin(e) for e in x]
t3 = time.clock()-start
print('numpy.sin标量计算耗时：%.4f'%t3, '秒')
