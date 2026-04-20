import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.ndimage import gaussian_filter1d

# 生成更平滑的数据（增加采样点）
days = np.linspace(0, 30, 600)
exp_data = []
for i in range(5):
    if i < 4:
        data = 70 * (1 - np.exp(-days / 5))
    else:
        data = 60 * (1 - np.exp(-days / 5))
    # 添加轻微噪声并平滑处理
    noisy_data = data + np.random.normal(0, 1.5, len(days))
    smoothed_data = gaussian_filter1d(noisy_data, sigma=5)
    exp_data.append(smoothed_data)

# 创建绘图
plt.figure(figsize=(12, 8))
sns.set_style("whitegrid")
palette = sns.color_palette("muted", 5)  # 更柔和的颜色

for i in range(5):
    line_color = palette[i]
    plt.plot(days, exp_data[i], color=line_color, linewidth=3, alpha=0.9)
    plt.fill_between(days, exp_data[i] - 2, exp_data[i] + 2,
                     color=line_color, alpha=0.15)  # 更透明的阴影

plt.title("Convolution Index Dynamics Across Experimental Groups", fontsize=18, pad=20)
plt.xlabel("Days", fontsize=16)
plt.ylabel("Convolution Index (Distance / Order Revenue)", fontsize=16)
plt.xticks(np.arange(0, 31, 5), fontsize=14)
plt.yticks(np.arange(0, 81, 10), fontsize=14)
plt.grid(True, linestyle='--', alpha=0.5, zorder=0)
plt.legend(["Exp1", "Exp2", "Exp3", "Exp4", "Exp5"], 
           loc="upper left", fontsize=14, framealpha=0.9)
plt.ylim(0, 80)
plt.tight_layout()
plt.savefig("convolution_index_plot_smooth.png", dpi=300)