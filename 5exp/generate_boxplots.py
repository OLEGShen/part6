import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 主数据目录
BASE_DIR = r'd:\study\codes\forPartSix\5exp'
# 结果保存目录
RESULTS_DIR = os.path.join(BASE_DIR, 'analysis_results')

# 确保结果目录存在
if not os.path.exists(RESULTS_DIR):
    os.makedirs(RESULTS_DIR)

# 实验列表
experiments = ['exp1', 'exp2', 'exp3', 'exp4', 'exp5']

all_rider_details = []

# 读取每个实验的详细骑手数据
for exp_name in experiments:
    rider_csv_path = os.path.join(RESULTS_DIR, f'{exp_name}_rider_details.csv')
    if os.path.exists(rider_csv_path):
        try:
            df = pd.read_csv(rider_csv_path)
            df['experiment'] = exp_name # 添加实验名称列
            all_rider_details.append(df)
            print(f"Loaded data for {exp_name}")
        except Exception as e:
            print(f"Error loading data for {exp_name}: {e}")
    else:
        print(f"Warning: File not found: {rider_csv_path}")

# 合并所有实验的数据
if all_rider_details:
    combined_df = pd.concat(all_rider_details, ignore_index=True)

    # 定义要绘制箱线图的指标
    metrics_to_plot = [
        ('individual_utility', 'Individual Utility'),
        ('revenue', 'Unscaled Revenue'),
        ('cost', 'Unscaled Cost')
    ]

    # 绘制箱线图
    fig, axes = plt.subplots(1, len(metrics_to_plot), figsize=(6 * len(metrics_to_plot), 6), sharey=False)

    for i, (metric, title) in enumerate(metrics_to_plot):
        if metric in combined_df.columns:
            sns.boxplot(x='experiment', y=metric, data=combined_df, ax=axes[i])
            axes[i].set_title(title)
            axes[i].set_xlabel('Experiment')
            axes[i].set_ylabel(metric.replace('_', ' ').title())
            axes[i].grid(axis='y', linestyle='--', alpha=0.7)
        else:
            print(f"Warning: Metric '{metric}' not found in combined data.")
            axes[i].set_title(f"{title} (Data Missing)")
            axes[i].set_xlabel('Experiment')
            axes[i].set_ylabel(metric.replace('_', ' ').title())

    plt.tight_layout()

    # 保存图表
    output_plot_path = os.path.join(RESULTS_DIR, 'three_boxplots_for_paper.png')
    try:
        plt.savefig(output_plot_path)
        print(f"Saved boxplots to: {output_plot_path}")
    except Exception as save_err:
        print(f"Error saving plot {output_plot_path}: {save_err}")

    plt.close()

else:
    print("No rider data loaded. Cannot generate boxplots.")

print("Boxplot generation script finished.")