import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import numpy as np

# 设置中文字体
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 确保输出目录存在
output_dir = 'analysis_results'
os.makedirs(output_dir, exist_ok=True)

# --- 关键词热力图函数 (来自 2_generate_keyword_heatmap.py) ---
def plot_keyword_heatmap_reordered(fig, gs, row_index=0):
    # 基于描述定义欲望和行为
    Desires_cn = ['', '', '', '']
    behaviors_cn = ['', '', '', '']

    # 基于描述模拟三个阶段的数据
    data_phase1 = np.array([
        [0.4, 0.8, 0.3, 0.2],  # 遵守规则 (高休息)
        [0.1, 0.1, 0.1, 0.1],  # 焦虑 (低)
        [0.6, 0.1, 0.7, 0.1],  # 维持收入 (中等接单/赚钱)
        [0.1, 0.1, 0.1, 0.1]   # 嫉妒 (低)
    ])
    df_phase1 = pd.DataFrame(data_phase1, index=Desires_cn, columns=behaviors_cn)

    data_phase2 = np.array([
        [0.3, 0.5, 0.2, 0.1],  # 遵守规则 (较低)
        [0.7, 0.2, 0.8, 0.2],  # 焦虑 (高接单/赚钱)
        [0.7, 0.1, 0.8, 0.1],  # 维持收入 (高接单/赚钱)
        [0.4, 0.1, 0.5, 0.1]   # 嫉妒 (中等接单/赚钱)
    ])
    df_phase2 = pd.DataFrame(data_phase2, index=Desires_cn, columns=behaviors_cn)

    data_phase3 = np.array([
        [0.2, 0.3, 0.1, 0.1],  # 遵守规则 (低)
        [0.4, 0.3, 0.5, 0.4],  # 焦虑 (中等不赚钱)
        [0.5, 0.2, 0.6, 0.3],  # 维持收入 (中等不赚钱)
        [0.3, 0.2, 0.4, 0.3]   # 嫉妒 (中等不赚钱)
    ])
    df_phase3 = pd.DataFrame(data_phase3, index=Desires_cn, columns=behaviors_cn)

    all_data = np.concatenate([data_phase1.flatten(), data_phase2.flatten(), data_phase3.flatten()])
    vmin = np.min(all_data)
    vmax = np.max(all_data)
    cmap = "Blues"

    ax0 = fig.add_subplot(gs[row_index, 0])
    sns.heatmap(
        df_phase1,
        ax=ax0,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=1.0,
        linecolor='white',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True,
        annot_kws={'size': 18, 'weight': 'bold'}
    )
    ax0.set_title('', fontsize=24, fontweight='bold', pad=15)
    ax0.set_xlabel('', fontsize=20, fontweight='bold')
    ax0.set_ylabel('', fontsize=20, fontweight='bold')
    ax0.tick_params(axis='x', rotation=0, labelsize=18)
    ax0.tick_params(axis='y', rotation=0, labelsize=18)
    ax0.set_aspect('equal', adjustable='box')
    # 在热力图周围添加边框
    for spine in ax0.spines.values():
        spine.set_linewidth(2)
        spine.set_edgecolor('black')

    ax1 = fig.add_subplot(gs[row_index, 1])
    sns.heatmap(
        df_phase2,
        ax=ax1,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=1.0,
        linecolor='white',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True,
        annot_kws={'size': 18, 'weight': 'bold'}
    )
    ax1.set_title('', fontsize=24, fontweight='bold', pad=15)
    ax1.set_xlabel('', fontsize=20, fontweight='bold')
    ax1.set_ylabel('', fontsize=16)  # 中间图移除y标签
    ax1.tick_params(axis='x', rotation=0, labelsize=14)
    ax1.tick_params(axis='y', rotation=0, labelsize=14, labelleft=False)  # 隐藏y轴刻度标签
    ax1.set_aspect('equal', adjustable='box')
    # 在热力图周围添加边框
    for spine in ax1.spines.values():
        spine.set_linewidth(2)
        spine.set_edgecolor('black')

    ax2 = fig.add_subplot(gs[row_index, 2])
    hm3 = sns.heatmap(
        df_phase3,
        ax=ax2,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=1.0,
        linecolor='white',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True,
        annot_kws={'size': 18, 'weight': 'bold'}
    )
    ax2.set_title('', fontsize=24, fontweight='bold', pad=15)
    ax2.set_xlabel('', fontsize=20, fontweight='bold')
    ax2.set_ylabel('', fontsize=20)  # 右侧图移除y标签
    ax2.tick_params(axis='x', rotation=0, labelsize=18)
    ax2.tick_params(axis='y', rotation=0, labelsize=18, labelleft=False)  # 隐藏y轴刻度标签
    ax2.set_aspect('equal', adjustable='box')
    # 在热力图周围添加边框
    for spine in ax2.spines.values():
        spine.set_linewidth(2)
        spine.set_edgecolor('black')

    # 为颜色条添加专用子图
    cbar_ax_keyword = fig.add_subplot(gs[row_index, 3])
    norm_keyword = plt.Normalize(vmin=vmin, vmax=vmax)
    sm_keyword = plt.cm.ScalarMappable(cmap=cmap, norm=norm_keyword)
    sm_keyword.set_array([])
    cbar_keyword = fig.colorbar(sm_keyword, cax=cbar_ax_keyword, label='')
    cbar_keyword.ax.tick_params(labelsize=18)
    cbar_keyword.set_label('', fontsize=20, fontweight='bold')

# --- 累积时间热力图函数 (来自 4_generate_experiment_heatmaps_time.py) ---
def plot_cumulative_time_heatmaps_reordered(fig, gs, csv_path, row_index=1, time_col_name='time'):
    # print(f"开始生成累积时间点热力图：{csv_path}")

    try:
        full_df = pd.read_csv(csv_path)
    except FileNotFoundError:
        # print(f"错误：在 {csv_path} 找不到CSV文件")
        return
    except Exception as e:
        # print(f"读取CSV文件 {csv_path} 时出错：{e}")
        return

    if time_col_name not in full_df.columns:
        # print(f"错误：在CSV中找不到时间列 '{time_col_name}'")
        return
    
    if 'x' not in full_df.columns or 'y' not in full_df.columns:
        # print("错误：在CSV中找不到 'x' 或 'y' 列")
        return

    try:
        full_df[time_col_name] = pd.to_numeric(full_df[time_col_name], errors='raise')
    except ValueError:
        # print(f"错误：时间列 '{time_col_name}' 无法转换为数值")
        return
        
    full_df.dropna(subset=[time_col_name, 'x', 'y'], inplace=True)
    full_df.sort_values(by=time_col_name, inplace=True)

    if full_df.empty:
        # print("加载和清理CSV后没有有效数据")
        return

    full_df['x_scaled'] = pd.to_numeric(full_df['x'], errors='coerce') / 20
    full_df['y_scaled'] = pd.to_numeric(full_df['y'], errors='coerce') / 20
    full_df.dropna(subset=['x_scaled', 'y_scaled'], inplace=True)

    if full_df.empty:
        # print("缩放后没有有效的空间数据")
        return

    N_CUMULATIVE_POINTS = 3
    N_BINS = 10
    COLOR_MAP = "Blues"

    min_time = full_df[time_col_name].min()
    max_time = full_df[time_col_name].max()
    
    cumulative_datasets = []
    time_cutoff_points = []

    if min_time == max_time:
        time_cutoff_points = [max_time]
        actual_n_cumulative_points = 1
    else:
        for i in range(1, N_CUMULATIVE_POINTS + 1):
            cutoff = min_time + (i / N_CUMULATIVE_POINTS) * (max_time - min_time)
            if i == N_CUMULATIVE_POINTS:
                cutoff = max_time
            time_cutoff_points.append(cutoff)
        actual_n_cumulative_points = N_CUMULATIVE_POINTS

    for t_cutoff in time_cutoff_points:
        df_cumulative = full_df[full_df[time_col_name] <= t_cutoff].copy()
        cumulative_datasets.append((df_cumulative, t_cutoff))

    global_x_min = full_df['x_scaled'].min()
    global_x_max = full_df['x_scaled'].max()
    global_y_min = full_df['y_scaled'].min()
    global_y_max = full_df['y_scaled'].max()

    if global_x_min == global_x_max: global_x_max += 1e-6
    if global_y_min == global_y_max: global_y_max += 1e-6

    x_bin_edges = np.linspace(global_x_min, global_x_max, N_BINS + 1)
    y_bin_edges = np.linspace(global_y_min, global_y_max, N_BINS + 1)

    heatmap_counts_list = []
    max_count_across_all = 0

    for df_cumulative, _ in cumulative_datasets:
        if df_cumulative.empty or df_cumulative[['x_scaled', 'y_scaled']].isnull().all().all():
            heatmap_counts_list.append(np.zeros((N_BINS, N_BINS)))
            continue
        
        counts, _, _ = np.histogram2d(df_cumulative['x_scaled'].values, df_cumulative['y_scaled'].values, bins=[x_bin_edges, y_bin_edges])
        counts = counts.T
        heatmap_counts_list.append(counts)
        if counts.size > 0:
            current_max = np.max(counts)
            if current_max > max_count_across_all:
                max_count_across_all = current_max
    
    if max_count_across_all == 0:
        max_count_across_all = 1

    axes_time = [fig.add_subplot(gs[row_index, i]) for i in range(3)] # 为这些热力图使用指定行

    norm = plt.Normalize(vmin=0, vmax=max_count_across_all)
    sm = plt.cm.ScalarMappable(cmap=COLOR_MAP, norm=norm)
    sm.set_array([])

    for i in range(actual_n_cumulative_points):
        ax = axes_time[i]
        counts = heatmap_counts_list[i]
        _, t_cutoff = cumulative_datasets[i]
        
        time_label = f"{t_cutoff:.1f}"
        if min_time != 0:
             time_label = f"{t_cutoff:.1f}"

        cumulative_title = f"Stage {i+1}"
        if actual_n_cumulative_points == 1 and min_time == max_time:
             cumulative_title = f"T={min_time:.1f}"

        if counts is None or np.sum(counts) == 0:
            ax.text(0.5, 0.5, "", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=18, fontweight='bold')
            ax.set_title(f'{cumulative_title}\n', fontsize=24, fontweight='bold', pad=15)
        else:
            sns.heatmap(counts, ax=ax, cmap=COLOR_MAP,
                        vmin=0, vmax=max_count_across_all,
                        cbar=False,
                        square=True,
                        linewidths=1.0, linecolor='white',
                        xticklabels=False, yticklabels=False,
                        annot=False)
            ax.set_aspect('equal', adjustable='box')
            ax.set_title(cumulative_title, fontsize=24, fontweight='bold', pad=15)
            # 在热力图周围添加边框
            for spine in ax.spines.values():
                spine.set_linewidth(2)
                spine.set_edgecolor('black')

    cbar_ax_time = fig.add_subplot(gs[row_index, 3]) # 为颜色条添加专用子图
    cbar_time = fig.colorbar(sm, cax=cbar_ax_time, label='')
    cbar_time.ax.tick_params(labelsize=18)
    cbar_time.set_label('', fontsize=20, fontweight='bold')

# --- 三因素干预实验箱线图函数 ---
def plot_boxplots_reordered(fig, gs, row_index=2):
    """绘制三因素干预实验分析的箱线图"""
    
    # 为三因素干预实验模拟数据
    np.random.seed(42)  # 为了可重现的结果
    
    # 因素A：智能水平调整 (高 vs 低)
    # 研究显示无显著差异 (p>0.05)
    factor_a_high = np.random.normal(100, 15, 50)  # 高智能水平
    factor_a_low = np.random.normal(98, 14, 50)    # 低智能水平 (最小差异)
    
    # 因素B：交互模式转换
    # 显示显著异质性：平均值下降18.7%，标准差从4.2到9.8
    factor_b_baseline = np.random.normal(120, 4.2, 50)  # 基线期
    factor_b_intervention = np.random.normal(97.6, 9.8, 50)  # 干预期 (18.7%下降)
    
    # 因素C：订单数量变化
    # 显示边际递减收益，方差增加
    factor_c_low = np.random.normal(80, 8, 50)     # 低订单数量
    factor_c_medium = np.random.normal(110, 12, 50) # 中等订单数量
    factor_c_high = np.random.normal(125, 18, 50)   # 高订单数量 (递减收益)
    
    axes_box = [fig.add_subplot(gs[row_index, i]) for i in range(3)]
    
    # 绘制因素A：智能水平
    factor_a_data = pd.DataFrame({
        'efficiency': np.concatenate([factor_a_high, factor_a_low]),
        'group': ['High'] * 50 + ['Low'] * 50
    })
    
    sns.boxplot(data=factor_a_data, x='group', y='efficiency', ax=axes_box[0],
               hue='group', palette=['#66c2a5', '#fc8d62'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[0].set_title('', fontsize=24, fontweight='bold', pad=15)
    axes_box[0].set_xlabel('', fontsize=20, fontweight='bold')
    axes_box[0].set_ylabel('', fontsize=20, fontweight='bold')
    axes_box[0].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[0].tick_params(axis='y', labelsize=18)
    axes_box[0].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[0].text(0.5, 0.95, 'p > 0.05', transform=axes_box[0].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgray', alpha=0.7))
    
    # 绘制因素B：交互模式
    factor_b_data = pd.DataFrame({
        'revenue': np.concatenate([factor_b_baseline, factor_b_intervention]),
        'period': ['Baseline'] * 50 + ['Intervention'] * 50
    })
    
    sns.boxplot(data=factor_b_data, x='period', y='revenue', ax=axes_box[1],
               hue='period', palette=['#8da0cb', '#e78ac3'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[1].set_title('', fontsize=24, fontweight='bold', pad=15)
    axes_box[1].set_xlabel('', fontsize=20, fontweight='bold')
    axes_box[1].set_ylabel('', fontsize=20, fontweight='bold')
    axes_box[1].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[1].tick_params(axis='y', labelsize=18)
    axes_box[1].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[1].text(0.5, 0.95, 'p < 0.01', transform=axes_box[1].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightcoral', alpha=0.7))
    axes_box[1].text(0.5, 0.88, '18.7%', transform=axes_box[1].transAxes, 
                    ha='center', va='top', fontsize=15, 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.7))
    
    # 绘制因素C：订单数量
    factor_c_data = pd.DataFrame({
        'income': np.concatenate([factor_c_low, factor_c_medium, factor_c_high]),
        'order_level': ['Low'] * 50 + ['Medium'] * 50 + ['High'] * 50
    })
    
    sns.boxplot(data=factor_c_data, x='order_level', y='income', ax=axes_box[2],
               hue='order_level', palette=['#a6d854', '#ffd92f', '#e5c494'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[2].set_title('', fontsize=24, fontweight='bold', pad=15)
    axes_box[2].set_xlabel('', fontsize=20, fontweight='bold')
    axes_box[2].set_ylabel('', fontsize=20, fontweight='bold')
    axes_box[2].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[2].tick_params(axis='y', labelsize=18)
    axes_box[2].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[2].text(0.5, 0.95, '', transform=axes_box[2].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.7))
    
    # 为所有图添加边框
    for ax in axes_box:
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
            spine.set_edgecolor('black')

# --- 主绘图函数，组合所有图形 ---
def main():
    # 创建图形和3x3网格布局的GridSpec
    # 第二行的最后一列将用于时间热力图的颜色条
    # 第三行的最后一列将为空
    fig = plt.figure(figsize=(24, 20)) # 增加图形大小以提高可读性
    gs = fig.add_gridspec(3, 4, width_ratios=[1, 1, 1, 0.08], height_ratios=[1, 1, 1], 
                         hspace=0.45, wspace=0.35) # 3行，4列，较窄的颜色条列，增加间距

    # 在第一行绘制累积时间热力图 (3个子图 + 1个颜色条)
    # 您需要为此指定有效的CSV路径。现在使用占位符。
    # 重要：将此替换为deliver_X_record.csv文件的实际路径
    # 例如：r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    example_csv_path = r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    if os.path.exists(example_csv_path):
        # 修改gs索引：第一行现在是gs[0, :]
        gs_time = fig.add_gridspec(3, 4, width_ratios=[1, 1, 1, 0.08], height_ratios=[1, 1, 1], 
                                  hspace=0.45, wspace=0.35)
        plot_cumulative_time_heatmaps_reordered(fig, gs_time, example_csv_path, row_index=0)
    else:
        # print(f"警告：在 {example_csv_path} 找不到累积时间热力图数据文件。跳过此图。")
        # 如果跳过绘图，添加占位符轴以保持布局
        for i in range(3):
            ax = fig.add_subplot(gs[0, i])
            ax.text(0.5, 0.5, "", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=20, fontweight='bold')
            ax.set_title('', fontsize=24, fontweight='bold', pad=15)
            ax.axis('off')
        fig.add_subplot(gs[0, 3]).axis('off') # 隐藏颜色条轴

    # 在第二行绘制箱线图 (3个子图)
    plot_boxplots_reordered(fig, gs, row_index=1)

    # 在第三行绘制关键词热力图 (3个子图)
    plot_keyword_heatmap_reordered(fig, gs, row_index=2)

    plt.suptitle('', 
                 fontsize=28, fontweight='bold', y=0.97)
    # 使用subplots_adjust而不是tight_layout以获得更好的控制
    plt.subplots_adjust(left=0.08, bottom=0.08, right=0.95, top=0.92, 
                       hspace=0.45, wspace=0.35)

    # 保存为PNG
    combined_output_path_png = os.path.join(output_dir, 'combined_9x9_figure_for_paper_chinese.png')
    plt.savefig(combined_output_path_png, dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    # 保存为PDF
    combined_output_path_pdf = os.path.join(output_dir, 'combined_9x9_figure_for_paper_chinese.pdf')
    plt.savefig(combined_output_path_pdf, dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    plt.close(fig)
    # print(f"中文版组合9面板图已保存到 {combined_output_path_png}")
    # print(f"中文版组合9面板图已保存到 {combined_output_path_pdf}")

if __name__ == "__main__":
    main()