import matplotlib.pyplot as plt
import numpy as np
# 设置字体为黑体
plt.rcParams['font.sans-serif'] = ['SimHei']

# 数据
U2=np.array([2.6, 4.4, 5.7, 6.9, 7.3 ,7.5,8.3, 9.0, 9.5, 9.9])
I2= np.array([25.5, 22, 19.2, 17.1, 15.5,15.2, 14.0, 13.0, 12.0, 11.0])

R2=np.array([100,200,300,400,500,520,600,700,800,900])-40
P2=U2*I2
# 绘制散点图

plt.scatter(R2, P2)
# 绘制二次曲线
x1 = np.linspace(0, 1000, 100)
y1 = np.polyval(np.polyfit(R2, P2, 2), x1)
plt.plot(x1, y1, 'r', label='Pmax={:.1f}W,对应的Rl={:.1f}'.format(np.max(y1),x1[np.argmax(y1)]))
# 设置标题和标签
plt.xlabel('R/Ω')
plt.ylabel('P/W')
plt.xlim(0,1000)

plt.legend()
plt.title('对功率的二次曲线拟合')
# 显示图形
plt.show( )