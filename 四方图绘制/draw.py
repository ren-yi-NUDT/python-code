import argparse
import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. 中文配置（适配不同系统）
plt.rcParams['font.sans-serif'] = ['SimHei', 'PingFang SC', 'WenQuanYi Micro Hei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 2. 读取并处理数据
satisfaction_df = pd.read_csv('satisfaction.csv')
importance_df = pd.read_csv('importance.csv')

def calculate_score(df, score_cols):
    total = df[score_cols].sum(axis=1)
    score = (df[score_cols[0]]*1 + df[score_cols[1]]*2 + df[score_cols[2]]*3 + 
             df[score_cols[3]]*4 + df[score_cols[4]]*5) / total
    return score

satisfaction_score_cols = ['很不满意（1分）', '较不满意（2分）', '一般（3分）', '较满意（4分）', '很满意（5分）']
importance_score_cols = ['不重要（1分）', '不太重要（2分）', '一般（3分）', '重要（4分）', '非常重要（5分）']

satisfaction_df['满意度得分'] = calculate_score(satisfaction_df, satisfaction_score_cols)
importance_df['重要度得分'] = calculate_score(importance_df, importance_score_cols)

merged_df = pd.merge(satisfaction_df, importance_df, on='测评指标')
merged_df = merged_df[['测评指标', '满意度得分', '重要度得分']]

# 3. 绘制四分图（优化重叠问题）
plt.figure(figsize=(10, 10))  # 增大图表尺寸，预留更多文字空间

avg_satisfaction = merged_df['满意度得分'].mean()
avg_importance = merged_df['重要度得分'].mean()

# 绘制分割线和象限标签
plt.axvline(x=avg_importance, color='gray', linestyle='--', linewidth=1, label='重要度均值')
plt.axhline(y=avg_satisfaction, color='gray', linestyle='--', linewidth=1, label='满意度均值')

# 标注四个象限名称（避免与点重叠）
plt.text(avg_importance+0.15, avg_satisfaction+0.15, 'A（优势区）', fontsize=10, color='green', weight='bold')
plt.text(avg_importance-0.4, avg_satisfaction+0.15, 'B（维持区）', fontsize=10, color='blue', weight='bold')
plt.text(avg_importance-0.4, avg_satisfaction-0.15, 'C（改进区）', fontsize=10, color='orange', weight='bold')
plt.text(avg_importance+0.15, avg_satisfaction-0.15, 'D（机会区）', fontsize=10, color='red', weight='bold')

# 4. 优化文本标注（核心解决重叠）
def adjust_text_position(x, y, used_positions, offset=0.02):
    """自动调整文本位置，避免重叠"""
    # 尝试4个方向的偏移（上、下、左、右）
    directions = [(0, offset), (0, -offset), (-offset, 0), (offset, 0),
                  (offset, offset), (-offset, offset), (offset, -offset), (-offset, -offset)]
    for dx, dy in directions:
        new_x = x + dx
        new_y = y + dy
        # 检查新位置是否与已用位置重叠（设置最小距离0.03）
        overlap = False
        for (ux, uy) in used_positions:
            if np.sqrt((new_x - ux)**2 + (new_y - uy)**2) < 0.03:
                overlap = True
                break
        if not overlap:
            used_positions.append((new_x, new_y))
            return new_x, new_y
    # 若所有方向都重叠，扩大偏移量
    return adjust_text_position(x, y, used_positions, offset=offset+0.01)

used_positions = []  # 记录已使用的文本位置

for idx, row in merged_df.iterrows():
    x = row['重要度得分']
    y = row['满意度得分']
    label = row['测评指标']
    
    # 判断象限和颜色
    if x >= avg_importance and y >= avg_satisfaction:
        color = 'green'
    elif x < avg_importance and y >= avg_satisfaction:
        color = 'blue'
    elif x < avg_importance and y < avg_satisfaction:
        color = 'orange'
    else:
        color = 'red'
    
    # 绘制散点（增大点的可读性）
    plt.scatter(x, y, color=color, s=60, alpha=0.7, edgecolors='black', linewidth=0.5)
    
    # 自动调整文本位置（避免重叠）
    text_x, text_y = adjust_text_position(x, y, used_positions)
    
    # 文本添加白色背景（避免被点/线遮挡）
    plt.text(
        text_x, text_y, label, fontsize=7.5,  # 缩小字体
        bbox=dict(boxstyle='round,pad=0.1', facecolor='white', alpha=0.8, edgecolor='none'),
        ha='center', va='center'
    )

# 5. 图表美化（提升可读性）
plt.title('满意度-重要度四分图', fontsize=14, weight='bold', pad=20)
plt.xlabel('重要度得分', fontsize=12)
plt.ylabel('满意度得分', fontsize=12)
plt.legend(loc='upper right', fontsize=10)
plt.grid(alpha=0.3, linestyle='-', linewidth=0.5)

# 调整坐标轴范围（避免点和文本超出图表）
x_margin = (merged_df['重要度得分'].max() - merged_df['重要度得分'].min()) * 0.1
y_margin = (merged_df['满意度得分'].max() - merged_df['满意度得分'].min()) * 0.1
plt.xlim(
    merged_df['重要度得分'].min() - x_margin,
    merged_df['重要度得分'].max() + x_margin
)
plt.ylim(
    merged_df['满意度得分'].min() - y_margin,
    merged_df['满意度得分'].max() + y_margin
)

plt.tight_layout()  # 自动调整布局
def _parse_args():
    p = argparse.ArgumentParser(description='绘制满意度-重要度四分图，并可保存为图片文件')
    p.add_argument('-o', '--output', help='输出图片路径（例如 out.png）。若未提供，仅显示不保存。')
    p.add_argument('--dpi', type=int, default=150, help='保存图片的 DPI，默认 150')
    return p.parse_args()


if __name__ == '__main__':
    args = _parse_args()

    if args.output:
        # 确保目录存在
        out_dir = os.path.dirname(os.path.abspath(args.output))
        if out_dir and not os.path.exists(out_dir):
            os.makedirs(out_dir, exist_ok=True)
        try:
            plt.savefig(args.output, dpi=args.dpi, bbox_inches='tight')
            print(f'已保存图片到: {os.path.abspath(args.output)}')
        except Exception as e:
            print(f'保存图片失败: {e}')

    plt.show()
