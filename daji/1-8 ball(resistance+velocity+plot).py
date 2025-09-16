from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']

# 计算小球在空气中向下作阻力落体运动中随时间的速度变化情况

import matplotlib.pyplot as plt
from numpy import sqrt, tanh, linspace

g = 9.8   # 单位：米/秒平方，重力加速度
m = 0.25  # 单位：千克
mu = 0.5

# 初始化时间向量
t = linspace(0, 3, 201)

# 根据落体运动速度方程计算小球的速度向量：
v = sqrt(m*g/mu)*tanh(sqrt(mu*g/m)*t)

### 将数据输出到文件：
##fp = open('vel.dat', 'w')
##for i in range(len(t)):
##    fp.write('%.1f, %.5f\n' %(t[i], v[i]))
##fp.close()
    
# 绘制速度随时间变化的曲线：
plt.plot(t, v, 'b-')
#plt.title('小球落体运动速度随时间变化的曲线', fontsize = 20)
#plt.xlabel('t(秒)', fontsize = 20)
#plt.ylabel('v(米/秒)', fontsize = 20)
plt.show()
