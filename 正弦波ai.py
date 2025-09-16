from matplotlib import pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation



fig, ax = plt.subplots()

# 准备数据
x = np.arange(0, 100, 0.1)
y = np.sin(x)

# 初始化一个空线条对象
line, = ax.plot([], [], lw=2)
ax.set_xlim(0, 4)
ax.set_ylim(-1.1, 1.1)
ax.xaxis.set_visible(False)
# 设置轴的范围


# 更新函数
def update(frame):
    # 更新线条的数据
    line.set_data(x[frame:frame+40], y[frame:frame+40])
    ax.set_xlim(x[frame],x[frame+40]) if frame<959 else ax.set_xlim(x[977],x[999])
    
    # 返回需要更新的艺术家对象列表
    return line,

# 创建动画对象
ani = FuncAnimation(fig, update, frames=len(x), interval=7)

# 显示图形
plt.show()