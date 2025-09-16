import numpy as np
matplotlib.use('Qt5Agg')  # 必须在导入pyplot之前调用
from matplotlib.animation import FuncAnimation
from matplotlib import pyplot as plt

# 创建图形和轴

fig, ax = plt.subplots()

# 准备数据
x = np.arange(0, 1000)
y = np.sin(x)

# 初始化一个空线条对象
line, = ax.plot([], [], lw=2)

# 设置轴的范围
ax.set_xlim(0, 1000)
ax.set_ylim(-1.5, 1.5)

# 更新函数
def update(frame):
    # 更新线条的数据
    line.set_data(x[:frame], y[:frame])
    # 返回线条对象，以便动画知道已经更新了什么
    return line,

# 创建动画对象
ani = FuncAnimation(fig, update, frames=len(x), interval=100)

# 显示图形
plt.show()



