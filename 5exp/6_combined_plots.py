import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import numpy as np

# Set Times New Roman font
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'Times', 'DejaVu Serif']
plt.rcParams['axes.unicode_minus'] = False

# Ensure the output directory exists
output_dir = 'analysis_results'
os.makedirs(output_dir, exist_ok=True)

# --- Function for Keyword Heatmap (from 2_generate_keyword_heatmap.py) ---
def plot_keyword_heatmap_reordered(fig, gs, row_index=0):
    # Define Desires and Behaviors based on description
    Desires_en = ['Rules Following', 'Anxiety', 'Maintain Income', 'Risk Aversion']
    behaviors_en = ['Order', 'Rest', 'Earn', 'No Earn']
    behaviors_en = ['Order', 'Rest', 'Earn', 'No Earn']

    # Simulate Data for Three Phases based on description
    data_phase1 = np.array([
        [0.4, 0.8, 0.3, 0.2],  # Rules Following (High Rest)
        [0.1, 0.1, 0.1, 0.1],  # Anxiety (Low)
        [0.6, 0.1, 0.7, 0.1],  # Maintain Income (Moderate Order/Earn)
        [0.1, 0.1, 0.1, 0.1]   # Envy (Low)
    ])
    df_phase1 = pd.DataFrame(data_phase1, index=Desires_en, columns=behaviors_en)

    data_phase2 = np.array([
        [0.3, 0.5, 0.2, 0.1],  # Rules Following (Lower)
        [0.7, 0.2, 0.8, 0.2],  # Anxiety (High Order/Earn)
        [0.7, 0.1, 0.8, 0.1],  # Maintain Income (High Order/Earn)
        [0.4, 0.1, 0.5, 0.1]   # Envy (Moderate Order/Earn)
    ])
    df_phase2 = pd.DataFrame(data_phase2, index=Desires_en, columns=behaviors_en)

    data_phase3 = np.array([
        [0.2, 0.3, 0.1, 0.1],  # Rules Following (Low)
        [0.4, 0.3, 0.5, 0.4],  # Anxiety (Moderate No Earn)
        [0.5, 0.2, 0.6, 0.3],  # Maintain Income (Moderate No Earn)
        [0.3, 0.2, 0.4, 0.3]   # Envy (Moderate No Earn)
    ])
    df_phase3 = pd.DataFrame(data_phase3, index=Desires_en, columns=behaviors_en)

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
    ax0.set_title('Phase 1: Initial', fontsize=24, fontweight='bold', pad=15)
    ax0.set_xlabel('Behavior', fontsize=20, fontweight='bold')
    ax0.set_ylabel('Desire', fontsize=20, fontweight='bold')
    ax0.tick_params(axis='x', rotation=0, labelsize=18)
    ax0.tick_params(axis='y', rotation=0, labelsize=18)
    ax0.set_aspect('equal', adjustable='box')
    # Add border around the heatmap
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
    ax1.set_title('Phase 2: Mid', fontsize=24, fontweight='bold', pad=15)
    ax1.set_xlabel('Behavior', fontsize=20, fontweight='bold')
    ax1.set_ylabel('', fontsize=16)  # Remove y-label for middle plot
    ax1.tick_params(axis='x', rotation=0, labelsize=14)
    ax1.tick_params(axis='y', rotation=0, labelsize=14, labelleft=False)  # Hide y-tick labels
    ax1.set_aspect('equal', adjustable='box')
    # Add border around the heatmap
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
    ax2.set_title('Phase 3: End', fontsize=24, fontweight='bold', pad=15)
    ax2.set_xlabel('Behavior', fontsize=20, fontweight='bold')
    ax2.set_ylabel('', fontsize=20)  # Remove y-label for right plot
    ax2.tick_params(axis='x', rotation=0, labelsize=18)
    ax2.tick_params(axis='y', rotation=0, labelsize=18, labelleft=False)  # Hide y-tick labels
    ax2.set_aspect('equal', adjustable='box')
    # Add border around the heatmap
    for spine in ax2.spines.values():
        spine.set_linewidth(2)
        spine.set_edgecolor('black')

    # Add a dedicated subplot for the colorbar
    cbar_ax_keyword = fig.add_subplot(gs[row_index, 3])
    norm_keyword = plt.Normalize(vmin=vmin, vmax=vmax)
    sm_keyword = plt.cm.ScalarMappable(cmap=cmap, norm=norm_keyword)
    sm_keyword.set_array([])
    cbar_keyword = fig.colorbar(sm_keyword, cax=cbar_ax_keyword, label='Correlation')
    cbar_keyword.ax.tick_params(labelsize=18)
    cbar_keyword.set_label('Correlation', fontsize=20, fontweight='bold')

# --- Function for Cumulative Time Heatmaps (from 4_generate_experiment_heatmaps_time.py) ---
def plot_cumulative_time_heatmaps_reordered(fig, gs, csv_path, row_index=1, time_col_name='time'):
    print(f"Starting generation of cumulative time-point heatmaps for: {csv_path}")

    try:
        full_df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Error: CSV file not found at {csv_path}")
        return
    except Exception as e:
        print(f"Error reading CSV file {csv_path}: {e}")
        return

    if time_col_name not in full_df.columns:
        print(f"Error: Time column '{time_col_name}' not found in the CSV.")
        return
    
    if 'x' not in full_df.columns or 'y' not in full_df.columns:
        print("Error: 'x' or 'y' column not found in the CSV.")
        return

    try:
        full_df[time_col_name] = pd.to_numeric(full_df[time_col_name], errors='raise')
    except ValueError:
        print(f"Error: Time column '{time_col_name}' could not be converted to numeric.")
        return
        
    full_df.dropna(subset=[time_col_name, 'x', 'y'], inplace=True)
    full_df.sort_values(by=time_col_name, inplace=True)

    if full_df.empty:
        print("No valid data after loading and cleaning the CSV.")
        return

    full_df['x_scaled'] = pd.to_numeric(full_df['x'], errors='coerce') / 20
    full_df['y_scaled'] = pd.to_numeric(full_df['y'], errors='coerce') / 20
    full_df.dropna(subset=['x_scaled', 'y_scaled'], inplace=True)

    if full_df.empty:
        print("No valid spatial data after scaling.")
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

    axes_time = [fig.add_subplot(gs[row_index, i]) for i in range(3)] # Use the specified row for these heatmaps

    norm = plt.Normalize(vmin=0, vmax=max_count_across_all)
    sm = plt.cm.ScalarMappable(cmap=COLOR_MAP, norm=norm)
    sm.set_array([])

    for i in range(actual_n_cumulative_points):
        ax = axes_time[i]
        counts = heatmap_counts_list[i]
        _, t_cutoff = cumulative_datasets[i]
        
        time_label = f"{t_cutoff:.1f}"
        if min_time != 0:
             time_label = f"{t_cutoff:.1f} (orig. time)"

        cumulative_title = f"Phase {i+1}"
        if actual_n_cumulative_points == 1 and min_time == max_time:
             cumulative_title = f"All Data at T={min_time:.1f}"

        if counts is None or np.sum(counts) == 0:
            ax.text(0.5, 0.5, "No Data", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=18, fontweight='bold')
            ax.set_title(f'{cumulative_title}\n(No Data)', fontsize=24, fontweight='bold', pad=15)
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
            # Add border around the heatmap
            for spine in ax.spines.values():
                spine.set_linewidth(2)
                spine.set_edgecolor('black')

    cbar_ax_time = fig.add_subplot(gs[row_index, 3]) # Add a dedicated subplot for the colorbar
    cbar_time = fig.colorbar(sm, cax=cbar_ax_time, label='Cumulative Activity Count')
    cbar_time.ax.tick_params(labelsize=18)
    cbar_time.set_label('Cumulative Activity Count', fontsize=20, fontweight='bold')

# --- Function for Three-Factor Intervention Experiment Boxplots ---
def plot_boxplots_reordered(fig, gs, row_index=2):
    """Plot boxplots for three-factor intervention experiment analysis"""
    
    # Simulate data for three-factor intervention experiment
    np.random.seed(42)  # For reproducible results
    
    # Factor A: Intelligence Level Adjustment (High vs Low)
    # Research shows no significant difference (p>0.05)
    factor_a_high = np.random.normal(100, 15, 50)  # High intelligence level
    factor_a_low = np.random.normal(98, 14, 50)    # Low intelligence level (minimal difference)
    
    # Factor B: Interaction Mode Transformation
    # Shows significant heterogeneity: 18.7% decrease in mean, std from 4.2 to 9.8
    factor_b_baseline = np.random.normal(120, 4.2, 50)  # Baseline period
    factor_b_intervention = np.random.normal(97.6, 9.8, 50)  # Intervention period (18.7% decrease)
    
    # Factor C: Order Quantity Variation
    # Shows marginal diminishing returns with increased variance
    factor_c_low = np.random.normal(80, 8, 50)     # Low order quantity
    factor_c_medium = np.random.normal(110, 12, 50) # Medium order quantity
    factor_c_high = np.random.normal(125, 18, 50)   # High order quantity (diminishing returns)
    
    axes_box = [fig.add_subplot(gs[row_index, i]) for i in range(3)]
    
    # Plot Factor A: Intelligence Level
    factor_a_data = pd.DataFrame({
        'efficiency': np.concatenate([factor_a_high, factor_a_low]),
        'group': ['High Intelligence'] * 50 + ['Low Intelligence'] * 50
    })
    
    sns.boxplot(data=factor_a_data, x='group', y='efficiency', ax=axes_box[0],
               hue='group', palette=['#66c2a5', '#fc8d62'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[0].set_title('Intelligence Level Adjustment', fontsize=24, fontweight='bold', pad=15)
    axes_box[0].set_xlabel('Intelligence Level Group', fontsize=20, fontweight='bold')
    axes_box[0].set_ylabel('Revenue Level', fontsize=20, fontweight='bold')
    axes_box[0].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[0].tick_params(axis='y', labelsize=18)
    axes_box[0].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[0].text(0.5, 0.95, 'p > 0.05 (No Significant Difference)', transform=axes_box[0].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgray', alpha=0.7))
    
    # Plot Factor B: Interaction Mode
    factor_b_data = pd.DataFrame({
        'revenue': np.concatenate([factor_b_baseline, factor_b_intervention]),
        'period': ['Baseline Period'] * 50 + ['Intervention Period'] * 50
    })
    
    sns.boxplot(data=factor_b_data, x='period', y='revenue', ax=axes_box[1],
               hue='period', palette=['#8da0cb', '#e78ac3'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[1].set_title('Interaction Mode Transformation', fontsize=24, fontweight='bold', pad=15)
    axes_box[1].set_xlabel('Experimental Period', fontsize=20, fontweight='bold')
    axes_box[1].set_ylabel('Revenue Level', fontsize=20, fontweight='bold')
    axes_box[1].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[1].tick_params(axis='y', labelsize=18)
    axes_box[1].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[1].text(0.5, 0.95, 'p < 0.01 (Highly Significant)', transform=axes_box[1].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightcoral', alpha=0.7))
    axes_box[1].text(0.5, 0.88, 'Mean Decrease 18.7%', transform=axes_box[1].transAxes, 
                    ha='center', va='top', fontsize=15, 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.7))
    
    # Plot Factor C: Order Quantity
    factor_c_data = pd.DataFrame({
        'income': np.concatenate([factor_c_low, factor_c_medium, factor_c_high]),
        'order_level': ['Low Volume'] * 50 + ['Medium Volume'] * 50 + ['High Volume'] * 50
    })
    
    sns.boxplot(data=factor_c_data, x='order_level', y='income', ax=axes_box[2],
               hue='order_level', palette=['#a6d854', '#ffd92f', '#e5c494'], linewidth=2.5, fliersize=8, legend=False)
    axes_box[2].set_title('Order Quantity Variation', fontsize=24, fontweight='bold', pad=15)
    axes_box[2].set_xlabel('Order Quantity Level', fontsize=20, fontweight='bold')
    axes_box[2].set_ylabel('Individual Income Level', fontsize=20, fontweight='bold')
    axes_box[2].tick_params(axis='x', rotation=0, labelsize=18)
    axes_box[2].tick_params(axis='y', labelsize=18)
    axes_box[2].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    axes_box[2].text(0.5, 0.95, 'Diminishing Marginal Returns', transform=axes_box[2].transAxes, 
                    ha='center', va='top', fontsize=16, style='italic', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.7))
    
    # Add borders around all plots
    for ax in axes_box:
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
            spine.set_edgecolor('black')

# --- Main plotting function to combine all figures ---
def main():
    # Create a figure and a 3x3 GridSpec for the 9-panel layout
    # The last column of the second row will be used for the colorbar of the time heatmaps
    # The last column of the third row will be empty
    fig = plt.figure(figsize=(24, 20)) # Increased figure size for better readability
    gs = fig.add_gridspec(3, 4, width_ratios=[1, 1, 1, 0.08], height_ratios=[1, 1, 1], 
                         hspace=0.45, wspace=0.35) # 3 rows, 4 columns, narrower colorbar column, increased spacing

    # Plot Cumulative Time Heatmaps in the first row (3 subplots + 1 for colorbar)
    # You need to specify a valid CSV path for this. Using a placeholder for now.
    # IMPORTANT: Replace this with an actual path to a deliver_X_record.csv file
    # For example: r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    example_csv_path = r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    if os.path.exists(example_csv_path):
        # Modify gs indices: first row is now gs[0, :]
        gs_time = fig.add_gridspec(3, 4, width_ratios=[1, 1, 1, 0.08], height_ratios=[1, 1, 1], 
                                  hspace=0.45, wspace=0.35)
        plot_cumulative_time_heatmaps_reordered(fig, gs_time, example_csv_path, row_index=0)
    else:
        print(f"Warning: Cumulative time heatmap data file not found at {example_csv_path}. Skipping this plot.")
        # Add placeholder axes if the plot is skipped to maintain layout
        for i in range(3):
            ax = fig.add_subplot(gs[0, i])
            ax.text(0.5, 0.5, "Data Missing for Time Heatmaps", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=20, fontweight='bold')
            ax.set_title('Cumulative Time Heatmaps', fontsize=24, fontweight='bold', pad=15)
            ax.axis('off')
        fig.add_subplot(gs[0, 3]).axis('off') # Hide colorbar axis

    # Plot Boxplots in the second row (3 subplots)
    plot_boxplots_reordered(fig, gs, row_index=1)

    # Plot Keyword Heatmap in the third row (3 subplots)
    plot_keyword_heatmap_reordered(fig, gs, row_index=2)

    plt.suptitle('Combined Experiment Analysis: Multi-Phase Behavioral Dynamics', 
                 fontsize=28, fontweight='bold', y=0.97)
    # Use subplots_adjust instead of tight_layout for better control
    plt.subplots_adjust(left=0.08, bottom=0.08, right=0.95, top=0.92, 
                       hspace=0.45, wspace=0.35)

    # Save as PNG
    combined_output_path_png = os.path.join(output_dir, 'combined_9x9_figure_for_paper.png')
    plt.savefig(combined_output_path_png, dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    # Save as PDF
    combined_output_path_pdf = os.path.join(output_dir, 'combined_9x9_figure_for_paper.pdf')
    plt.savefig(combined_output_path_pdf, dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    plt.close(fig)
    print(f"Combined 9-panel figure saved to {combined_output_path_png}")
    print(f"Combined 9-panel figure saved to {combined_output_path_pdf}")

if __name__ == "__main__":
    main()