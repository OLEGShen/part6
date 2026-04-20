import numpy as np
import matplotlib.pyplot as plt

# ——— 全局样式设置 ———
plt.style.use('seaborn-v0_8-whitegrid') # 使用更学术的样式
plt.rcParams.update({
    'font.family': 'sans-serif', # 可以考虑 'Times New Roman' 或 'Arial'，但 'sans-serif' 兼容性好
    'font.sans-serif': ['Arial', 'DejaVu Sans'], # 优先使用 Arial
    'font.size': 10, # 统一调整基础字号
    'axes.titlesize': 12, # 坐标轴标题字号
    'axes.labelsize': 10, # 坐标轴标签字号
    'xtick.labelsize': 9, # X轴刻度字号
    'ytick.labelsize': 9, # Y轴刻度字号
    'legend.fontsize': 9,
    'axes.titleweight': 'bold',
    'axes.labelweight': 'normal', # 标签权重正常
    'figure.dpi': 300,
    'lines.linewidth': 1.0, # 线条宽度
    'patch.edgecolor': 'black', # 箱线图等patch的边框颜色
    'axes.edgecolor': 'black', # 坐标轴边框颜色
    'grid.color': 'grey',      # 网格线颜色
    'grid.linestyle': '--',    # 网格线样式
    'grid.linewidth': 0.5,     # 网格线宽度
    'grid.alpha': 0.7          # 网格线透明度
})

np.random.seed(42)

# ——— 数据与配置 ———
# 使用更学术的颜色方案，例如灰度或柔和的颜色
# 这里我们用 seaborn 的 pastel 调色板中的颜色，或者自定义更专业的颜色
import seaborn as sns
palette_intelligence = sns.color_palette("Blues_d", 3) # 深浅蓝色系
palette_interaction = sns.color_palette("Purples_d", 3) # 深浅紫色系
palette_order = sns.color_palette("Greens_d", 5)    # 深浅绿色系

configs = [
    {
        'title': 'Intelligence Level Impact',
        'data': [
            np.random.normal(198, 0.8, 200),  # High
            np.random.normal(197, 0.7, 200),  # Medium
            np.random.normal(196, 0.9, 200),  # Low
        ],
        'labels': ['High\n(n=200)', 'Medium\n(n=200)', 'Low\n(n=200)'],
        'colors': [palette_intelligence[0], palette_intelligence[1], palette_intelligence[2]]
    },
    {
        'title': 'Interaction Structure Effect',
        'data': [
            np.random.normal(170, 0.8, 200),  # None
            np.random.normal(180, 0.7, 200),  # Low Density
            np.random.normal(195, 0.6, 200),  # High Density
        ],
        'labels': ['None\n(n=200)', 'Low Density\n(n=200)', 'High Density\n(n=200)'],
        'colors': [palette_interaction[0], palette_interaction[1], palette_interaction[2]]
    },
    {
        'title': 'Order Quantity Variation Impact',
        'data': [
            np.random.normal(160, 0.5, 200),  # Very Low
            np.random.normal(170, 0.6, 200),  # Low
            np.random.normal(175, 1.0, 200),  # Medium (start of increased variance)
            np.random.normal(176, 1.5, 200),  # High (more variance, similar mean)
            np.random.normal(177, 2.0, 200),  # Very High (most variance, similar mean)
        ],
        'labels': [
            'Very Low\n(n=200)', 'Low\n(n=200)', 'Medium\n(n=200)', 
            'High\n(n=200)', 'Very High\n(n=200)'
        ],
        'colors': [palette_order[0], palette_order[1], palette_order[2], palette_order[3], palette_order[4]]
    }
]

# ——— 绘图 ———
fig, axes = plt.subplots(1, 3, figsize=(15, 5), constrained_layout=True) # 调整图像尺寸

for ax, cfg in zip(axes, configs):
    bp = ax.boxplot(
        cfg['data'],
        notch=False,  # 学术图中 Notch 不常用，除非特别强调中位数置信区间
        patch_artist=True,
        widths=0.5,   # 调整箱体宽度
        showfliers=False, # 通常不显示异常值，或用特定方式标记
        boxprops=dict(edgecolor='black', linewidth=0.75), # 箱体边框
        whiskerprops=dict(color='black', linewidth=0.75, linestyle='-'), # 须线
        capprops=dict(color='black', linewidth=0.75), # 须末端横线
        medianprops=dict(color='black', linewidth=1.5) # 中位数线，加粗黑色
    )
    # 上色
    for patch, color in zip(bp['boxes'], cfg['colors']):
        patch.set_facecolor(color)
        patch.set_alpha(0.7) # 轻微透明度
    
    # 坐标与标题
    ax.set_title(cfg['title'], pad=10)
    ax.set_xticks(range(1, len(cfg['labels'])+1))
    ax.set_xticklabels(cfg['labels'], rotation=0, ha='center') # X轴标签不旋转，居中
    ax.set_ylabel('Revenue (Normalized)')
    
    # 移除Y轴顶部和右侧的 spines (边框线)，更简洁
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # 确保网格线在数据下方
    ax.set_axisbelow(True)
    # ax.yaxis.grid(True) # 使用 rcParams 中定义的网格样式

# plt.suptitle('Comparative Analysis of Experimental Factors on Revenue', fontsize=14, fontweight='bold', y=1.02)
plt.savefig('cal_two_academic.png', dpi=300, bbox_inches='tight') # 保存为新文件名
print("Academic style plot saved to cal_two_academic.png")
