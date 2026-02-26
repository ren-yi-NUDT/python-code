import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch, ArrowStyle

# 配置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 设置图形大小
fig, ax = plt.subplots(figsize=(12, 8))

# 隐藏坐标轴
ax.axis('off')
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)

# 定义方框尺寸
box_width = 0.12
box_height = 0.08

# 左侧自变量 X (5个维度) 的y坐标
x_ys = [0.8, 0.65, 0.5, 0.35, 0.2]  # 从上到下
x_labels = [
    ('DA', '数据采集'),
    ('DT', '数据传输'),
    ('DS', '数据存储'),
    ('DM', '数据管理'),
    ('DSC', '数据安全')
]

# 绘制左侧方框
for i, (short, full) in enumerate(x_labels):
    y = x_ys[i]
    rect = patches.Rectangle((0.1, y - box_height/2), box_width, box_height,
                             linewidth=2, edgecolor='black', facecolor='lightblue')
    ax.add_patch(rect)
    ax.text(0.1 + box_width/2, y, short, ha='center', va='center', fontsize=12, fontweight='bold')
    ax.text(0.1 + box_width/2, y - box_height/2 - 0.02, full, ha='center', va='top', fontsize=8, color='gray')

# 中间中介变量 M
m_y = 0.5
rect_m = patches.Rectangle((0.45, m_y - box_height/2), box_width, box_height,
                           linewidth=2, edgecolor='black', facecolor='lightgreen')
ax.add_patch(rect_m)
ax.text(0.45 + box_width/2, m_y, 'IC', ha='center', va='center', fontsize=12, fontweight='bold')
ax.text(0.45 + box_width/2, m_y - box_height/2 - 0.02, '产业大脑协同', ha='center', va='top', fontsize=8, color='gray')

# 右侧因变量 Y (2个维度)
y_ys = [0.65, 0.35]
y_labels = [
    ('DGS', '数智化服务'),
    ('DGC', '数字化双碳')
]
for i, (short, full) in enumerate(y_labels):
    y = y_ys[i]
    rect = patches.Rectangle((0.8, y - box_height/2), box_width, box_height,
                             linewidth=2, edgecolor='black', facecolor='lightcoral')
    ax.add_patch(rect)
    ax.text(0.8 + box_width/2, y, short, ha='center', va='center', fontsize=12, fontweight='bold')
    ax.text(0.8 + box_width/2, y - box_height/2 - 0.02, full, ha='center', va='top', fontsize=8, color='gray')

# 绘制路径a箭头 (X -> M)
for x_y in x_ys:
    arrow = FancyArrowPatch((0.1 + box_width, x_y), (0.45, m_y),
                            arrowstyle='->', mutation_scale=20, linewidth=1.5, color='blue', alpha=0.7)
    ax.add_patch(arrow)

# 绘制路径b箭头 (M -> Y)
for y_y in y_ys:
    arrow = FancyArrowPatch((0.45 + box_width, m_y), (0.8, y_y),
                            arrowstyle='->', mutation_scale=20, linewidth=1.5, color='green', alpha=0.7)
    ax.add_patch(arrow)

# 绘制路径c' 直接效应 (用虚线箭头从左组指向右组)
# 选取左侧组中心偏右位置和右侧组中心偏左位置
start_x = 0.1 + box_width + 0.02
end_x = 0.8 - 0.02
start_y = sum(x_ys)/len(x_ys)  # 左侧组平均y
end_y = sum(y_ys)/len(y_ys)    # 右侧组平均y
arrow_direct = FancyArrowPatch((start_x, start_y), (end_x, end_y),
                                arrowstyle='->', linestyle='dashed', linewidth=2,
                                color='red', alpha=0.8, mutation_scale=25)
ax.add_patch(arrow_direct)
# 添加标注
ax.text((start_x+end_x)/2, (start_y+end_y)/2 + 0.05, "c' path (直接效应)",
        ha='center', va='bottom', fontsize=10, color='red', style='italic')

# 添加标题
ax.set_title('数字化转型赋能新质生产力：中介效应研究框架', fontsize=16, fontweight='bold', pad=20)

# 添加图注
ax.text(0.5, 0.05, '路径a: X→M (蓝色)   路径b: M→Y (绿色)   虚线: 直接效应c',ha='center', va='center', fontsize=10, bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

# 调整布局，保存图片
plt.tight_layout()
plt.savefig('research_framework.png', dpi=300, bbox_inches='tight')
plt.show()