import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import rcParams

# 设置中文字体
rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
rcParams['axes.unicode_minus'] = False

# 实验数据
data = {
    '实验次数': [15, 4, 1],
    '单位订单需要劳动成本': ['>60', '>50', '<50'],
    '内卷程度': ['高', '中', '低']
}

# 为了绘制折线图，我们需要数值化的劳动成本
# 使用中位数作为代表值
labor_cost_numeric = [65, 55, 45]  # 对应 >60, >50, <50 的代表值

# 创建图形和子图
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
fig.suptitle('50个骑手，高智能，无网络交互实验结果分析', fontsize=16, fontweight='bold')

# 柱状图 - 实验次数 vs 内卷程度
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']  # 红色(高), 青色(中), 蓝色(低)
bars = ax1.bar(data['内卷程度'], data['实验次数'], color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)

# 在柱状图上添加数值标签
for i, (bar, value) in enumerate(zip(bars, data['实验次数'])):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.2,
             f'{value}次', ha='center', va='bottom', fontsize=12, fontweight='bold')
    # 添加劳动成本标签
    ax1.text(bar.get_x() + bar.get_width()/2., height/2,
             data['单位订单需要劳动成本'][i], ha='center', va='center', 
             fontsize=10, color='white', fontweight='bold')

ax1.set_title('实验次数分布（按内卷程度）', fontsize=14, fontweight='bold', pad=20)
ax1.set_xlabel('内卷程度', fontsize=12, fontweight='bold')
ax1.set_ylabel('实验次数', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')
ax1.set_ylim(0, max(data['实验次数']) * 1.2)

# 美化柱状图
for spine in ax1.spines.values():
    spine.set_linewidth(1.5)

# 折线图 - 劳动成本 vs 实验次数
line = ax2.plot(labor_cost_numeric, data['实验次数'], 
                marker='o', linewidth=3, markersize=10, 
                color='#E74C3C', markerfacecolor='#C0392B', 
                markeredgecolor='white', markeredgewidth=2)

# 在折线图上添加数据点标签
for i, (x, y) in enumerate(zip(labor_cost_numeric, data['实验次数'])):
    ax2.annotate(f'({x}, {y}次)\n{data["内卷程度"][i]}', 
                xy=(x, y), xytext=(10, 10), 
                textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.3', facecolor=colors[i], alpha=0.7),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'),
                fontsize=10, fontweight='bold')

ax2.set_title('劳动成本与实验次数关系', fontsize=14, fontweight='bold', pad=20)
ax2.set_xlabel('单位订单劳动成本', fontsize=12, fontweight='bold')
ax2.set_ylabel('实验次数', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.set_xlim(40, 70)
ax2.set_ylim(0, max(data['实验次数']) * 1.2)

# 美化折线图
for spine in ax2.spines.values():
    spine.set_linewidth(1.5)

# 添加图例和说明
legend_elements = [plt.Rectangle((0,0),1,1, facecolor=colors[i], alpha=0.8, label=f'{data["内卷程度"][i]}内卷 ({data["单位订单需要劳动成本"][i]})') 
                  for i in range(len(colors))]
fig.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, 0.02), 
          ncol=3, fontsize=11, frameon=True, fancybox=True, shadow=True)

# 调整布局
plt.tight_layout()
plt.subplots_adjust(top=0.85, bottom=0.15)

# 保存图片
plt.savefig('d:\\study\\codes\\forPartSix\\5exp\\analysis_results\\experiment_analysis_chart.png', 
            dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

# 打印数据摘要
print("\n=== 实验数据摘要 ===")
print(f"实验条件: 50个骑手，高智能，无网络交互")
print(f"总实验次数: {sum(data['实验次数'])}次")
print("\n详细分布:")
for i in range(len(data['实验次数'])):
    percentage = (data['实验次数'][i] / sum(data['实验次数'])) * 100
    print(f"  {data['内卷程度'][i]}内卷 ({data['单位订单需要劳动成本'][i]}): {data['实验次数'][i]}次 ({percentage:.1f}%)")

print("\n=== 内卷程度分析 ===")
print(f"高内卷实验占比: {(15/20)*100:.1f}%")
print(f"中内卷实验占比: {(4/20)*100:.1f}%")
print(f"低内卷实验占比: {(1/20)*100:.1f}%")
print("\n结论: 高内卷情况下实验次数最多，说明高智能骑手在无网络交互环境中更容易产生内卷现象")