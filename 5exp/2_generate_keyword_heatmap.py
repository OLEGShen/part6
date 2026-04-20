import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import numpy as np

# Ensure the output directory exists
output_dir = 'analysis_results'
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'phase_intention_behavior_heatmaps.png') # Changed output filename

# --- Define Intentions and Behaviors based on description ---
# Intentions mentioned in the text across phases
intentions_en = ['Rules Following', 'Anxiety', 'Risk Aversion', 'Maintain Income', 'Efficiency First', 'Envy']
# Behaviors used in the original script (mapping to described patterns conceptually)
behaviors_en = ['Order', 'Rest', 'Earn', 'No Earn']

# --- Simulate Data for Three Phases based on description ---
# Data values are simulated correlations (0.0 to 1.0) reflecting described dominance.

# Phase 1: Initial (Rules Following Dominant, Rest-dominated Behavior)
data_phase1 = np.array([
    [0.4, 0.8, 0.3, 0.2],  # Rules Following (High Rest)
    [0.1, 0.1, 0.1, 0.1],  # Anxiety (Low)
    [0.2, 0.5, 0.2, 0.4],  # Risk Aversion (Moderate Rest/No Earn)
    [0.6, 0.1, 0.7, 0.1],  # Maintain Income (Moderate Order/Earn)
    [0.7, 0.1, 0.8, 0.1],  # Efficiency First (High Order/Earn)
    [0.1, 0.1, 0.1, 0.1]   # Envy (Low)
])
df_phase1 = pd.DataFrame(data_phase1, index=intentions_en, columns=behaviors_en)

# Phase 2: Mid (Anxiety Transition, Order-grabbing intensive Behavior)
data_phase2 = np.array([
    [0.3, 0.5, 0.2, 0.1],  # Rules Following (Lower)
    [0.7, 0.2, 0.8, 0.2],  # Anxiety (High Order/Earn)
    [0.3, 0.4, 0.3, 0.3],  # Risk Aversion (Moderate)
    [0.7, 0.1, 0.8, 0.1],  # Maintain Income (High Order/Earn)
    [0.8, 0.1, 0.9, 0.1],  # Efficiency First (Very High Order/Earn)
    [0.4, 0.1, 0.5, 0.1]   # Envy (Moderate Order/Earn)
])
df_phase2 = pd.DataFrame(data_phase2, index=intentions_en, columns=behaviors_en)

# Phase 3: End (Risk Aversion Core, Waiting-for-order rigid Behavior)
data_phase3 = np.array([
    [0.2, 0.3, 0.1, 0.1],  # Rules Following (Low)
    [0.4, 0.3, 0.5, 0.4],  # Anxiety (Moderate No Earn)
    [0.3, 0.7, 0.2, 0.8],  # Risk Aversion (High Rest/No Earn)
    [0.5, 0.2, 0.6, 0.3],  # Maintain Income (Moderate No Earn)
    [0.6, 0.2, 0.7, 0.3],  # Efficiency First (Moderate No Earn)
    [0.3, 0.2, 0.4, 0.3]   # Envy (Moderate No Earn)
])
df_phase3 = pd.DataFrame(data_phase3, index=intentions_en, columns=behaviors_en)

# --- Plotting --- #
sns.set_theme(style="white")

fig, axes = plt.subplots(1, 3, figsize=(24, 8)) # 1 row, 3 columns for subplots, slightly taller

# 统一色阶范围（所有数据的最大最小值）
all_data = np.concatenate([data_phase1.flatten(), data_phase2.flatten(), data_phase3.flatten()])
vmin = np.min(all_data)
vmax = np.max(all_data)
cmap = "Blues"  # 统一色彩方案，与4_generate_experiment_heatmaps_time.py保持一致

# Heatmap 1: Initial Phase
sns.heatmap(
    df_phase1,
    ax=axes[0],
    annot=True,
    fmt=".2f",
    cmap=cmap,
    linewidths=.5,
    linecolor='lightgray',
    vmin=vmin,
    vmax=vmax,
    cbar=False
)
axes[0].set_title('Phase 1: Initial (Rules Following Dominant)', fontsize=14)
axes[0].set_xlabel('Behavior', fontsize=12)
axes[0].set_ylabel('Intention', fontsize=12)
axes[0].tick_params(axis='x', rotation=0)
axes[0].tick_params(axis='y', rotation=0)

# Heatmap 2: Mid Phase
sns.heatmap(
    df_phase2,
    ax=axes[1],
    annot=True,
    fmt=".2f",
    cmap=cmap,
    linewidths=.5,
    linecolor='lightgray',
    vmin=vmin,
    vmax=vmax,
    cbar=False
)
axes[1].set_title('Phase 2: Mid (Anxiety Transition)', fontsize=14)
axes[1].set_xlabel('Behavior', fontsize=12)
axes[1].set_ylabel('Intention', fontsize=12)
axes[1].tick_params(axis='x', rotation=0)
axes[1].tick_params(axis='y', rotation=0)

# Heatmap 3: End Phase
hm3 = sns.heatmap(
    df_phase3,
    ax=axes[2],
    annot=True,
    fmt=".2f",
    cmap=cmap,
    linewidths=.5,
    linecolor='lightgray',
    vmin=vmin,
    vmax=vmax,
    cbar=True,
    cbar_ax=None  # 稍后手动添加颜色条
)
axes[2].set_title('Phase 3: End (Risk Aversion Core)', fontsize=14)
axes[2].set_xlabel('Behavior', fontsize=12)
axes[2].set_ylabel('Intention', fontsize=12)
axes[2].tick_params(axis='x', rotation=0)
axes[2].tick_params(axis='y', rotation=0)

# 只保留一个统一的颜色条（放在最后一个子图右侧）
# 获取最后一个热力图的颜色条对象
cbar = hm3.collections[0].colorbar
cbar.set_label('Correlation')

# 调整布局和保存
plt.suptitle('Intention vs Behavior Correlation Heatmaps Across Phases', fontsize=18, y=1.02)
plt.tight_layout(rect=[0, 0, 1, 0.98])
plt.savefig(output_path, dpi=300)

print(f"Combined heatmap saved to {output_path}")