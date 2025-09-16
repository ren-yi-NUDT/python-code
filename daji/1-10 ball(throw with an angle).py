# 本程序计算小球向上斜抛在不同时间点的高度

from math import tan, cos, pi

g = 9.8     # 米/秒**2
v0 = 25     # 千米/小时
theta = 60  # 角度
y0 = 1      # 米
x = 0.5     # 米

# 单位换算
v0 = v0/3.6 # 将千米/小时换算成米/秒
theta = theta/180*pi  # 将角度换算成弧度（注意cos函数的参数为弧度单位）

# 计算y值
y = x*tan(theta) - 1/(2*v0**2)*g*x**2/(cos(theta)**2)+y0
# y = x*tan(theta) - g*x**2/(2*(v0*cos(theta))**2)+y0
print("参数值：v0=%d千米/小时, theta=%d度，y0=%d米，x=%.1f米" %(v0, theta/pi*180, y0, x))
print("y值计算结果为：%.5f米" %y)
