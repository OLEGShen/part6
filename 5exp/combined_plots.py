import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import numpy as np

# Ensure the output directory exists
output_dir = 'analysis_results'
os.makedirs(output_dir, exist_ok=True)

# --- Function for Keyword Heatmap (from 2_generate_keyword_heatmap.py) ---
def plot_keyword_heatmap(fig, gs):
    # Define Intentions and Behaviors based on description
    intentions_en = ['Rules Following', 'Anxiety', 'Risk Aversion', 'Maintain Income', 'Efficiency First', 'Envy']
    behaviors_en = ['Order', 'Rest', 'Earn', 'No Earn']

    # Simulate Data for Three Phases based on description
    data_phase1 = np.array([
        [0.4, 0.8, 0.3, 0.2],  # Rules Following (High Rest)
        [0.1, 0.1, 0.1, 0.1],  # Anxiety (Low)
        [0.2, 0.5, 0.2, 0.4],  # Risk Aversion (Moderate Rest/No Earn)
        [0.6, 0.1, 0.7, 0.1],  # Maintain Income (Moderate Order/Earn)
        [0.7, 0.1, 0.8, 0.1],  # Efficiency First (High Order/Earn)
        [0.1, 0.1, 0.1, 0.1]   # Envy (Low)
    ])
    df_phase1 = pd.DataFrame(data_phase1, index=intentions_en, columns=behaviors_en)

    data_phase2 = np.array([
        [0.3, 0.5, 0.2, 0.1],  # Rules Following (Lower)
        [0.7, 0.2, 0.8, 0.2],  # Anxiety (High Order/Earn)
        [0.3, 0.4, 0.3, 0.3],  # Risk Aversion (Moderate)
        [0.7, 0.1, 0.8, 0.1],  # Maintain Income (High Order/Earn)
        [0.8, 0.1, 0.9, 0.1],  # Efficiency First (Very High Order/Earn)
        [0.4, 0.1, 0.5, 0.1]   # Envy (Moderate Order/Earn)
    ])
    df_phase2 = pd.DataFrame(data_phase2, index=intentions_en, columns=behaviors_en)

    data_phase3 = np.array([
        [0.2, 0.3, 0.1, 0.1],  # Rules Following (Low)
        [0.4, 0.3, 0.5, 0.4],  # Anxiety (Moderate No Earn)
        [0.3, 0.7, 0.2, 0.8],  # Risk Aversion (High Rest/No Earn)
        [0.5, 0.2, 0.6, 0.3],  # Maintain Income (Moderate No Earn)
        [0.6, 0.2, 0.7, 0.3],  # Efficiency First (Moderate No Earn)
        [0.3, 0.2, 0.4, 0.3]   # Envy (Moderate No Earn)
    ])
    df_phase3 = pd.DataFrame(data_phase3, index=intentions_en, columns=behaviors_en)

    all_data = np.concatenate([data_phase1.flatten(), data_phase2.flatten(), data_phase3.flatten()])
    vmin = np.min(all_data)
    vmax = np.max(all_data)
    cmap = "Blues"

    ax0 = fig.add_subplot(gs[0, 0])
    sns.heatmap(
        df_phase1,
        ax=ax0,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=.5,
        linecolor='lightgray',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True
    )
    ax0.set_title('Phase 1: Initial', fontsize=12)
    ax0.set_xlabel('Behavior', fontsize=10)
    ax0.set_ylabel('Intention', fontsize=10)
    ax0.tick_params(axis='x', rotation=0, labelsize=9)
    ax0.tick_params(axis='y', rotation=0, labelsize=9)

    ax1 = fig.add_subplot(gs[0, 1])
    sns.heatmap(
        df_phase2,
        ax=ax1,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=.5,
        linecolor='lightgray',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True
    )
    ax1.set_title('Phase 2: Mid', fontsize=12)
    ax1.set_xlabel('Behavior', fontsize=10)
    ax1.set_ylabel('Intention', fontsize=10)
    ax1.tick_params(axis='x', rotation=0, labelsize=9)
    ax1.tick_params(axis='y', rotation=0, labelsize=9)

    ax2 = fig.add_subplot(gs[0, 2])
    hm3 = sns.heatmap(
        df_phase3,
        ax=ax2,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        linewidths=.5,
        linecolor='lightgray',
        vmin=vmin,
        vmax=vmax,
        cbar=False,
        square=True
    )
    ax2.set_title('Phase 3: End', fontsize=12)
    ax2.set_xlabel('Behavior', fontsize=10)
    ax2.set_ylabel('Intention', fontsize=10)
    ax2.tick_params(axis='x', rotation=0, labelsize=9)
    ax2.tick_params(axis='y', rotation=0, labelsize=9)

    # Add a dedicated subplot for the colorbar for the first row
    cbar_ax_keyword = fig.add_subplot(gs[0, 3])
    norm_keyword = plt.Normalize(vmin=vmin, vmax=vmax)
    sm_keyword = plt.cm.ScalarMappable(cmap=cmap, norm=norm_keyword)
    sm_keyword.set_array([])
    cbar_keyword = fig.colorbar(sm_keyword, cax=cbar_ax_keyword, label='Correlation')
    cbar_keyword.ax.tick_params(labelsize=9)
    cbar_keyword.set_label('Correlation', fontsize=10)

# --- Function for Cumulative Time Heatmaps (from 4_generate_experiment_heatmaps_time.py) ---
def plot_cumulative_time_heatmaps(fig, gs, csv_path, time_col_name='time'):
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

    axes_time = [fig.add_subplot(gs[1, i]) for i in range(3)] # Use the second row for these heatmaps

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

        cumulative_title = f"Cumulative up to T={time_label}"
        if actual_n_cumulative_points == 1 and min_time == max_time:
             cumulative_title = f"All Data at T={min_time:.1f}"

        if counts is None or np.sum(counts) == 0:
            ax.text(0.5, 0.5, "No Data", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=9)
            ax.set_title(f'{cumulative_title}\n(No Data)', fontsize=11)
        else:
            sns.heatmap(counts, ax=ax, cmap=COLOR_MAP,
                        vmin=0, vmax=max_count_across_all,
                        cbar=False,
                        square=True,
                        linewidths=.5, linecolor='lightgray',
                        xticklabels=False, yticklabels=False,
                        annot=False)
            ax.set_aspect('equal', adjustable='box')
            ax.set_title(cumulative_title, fontsize=11)

    cbar_ax_time = fig.add_subplot(gs[1, 3]) # Add a dedicated subplot for the colorbar
    cbar_time = fig.colorbar(sm, cax=cbar_ax_time, label='Cumulative Activity Count')
    cbar_time.ax.tick_params(labelsize=9)
    cbar_time.set_label('Cumulative Activity Count', fontsize=10)

# --- Function for Boxplots (from generate_boxplots.py) ---
def plot_boxplots(fig, gs):
    BASE_DIR = r'd:\study\codes\forPartSix\5exp'
    RESULTS_DIR = os.path.join(BASE_DIR, 'analysis_results')

    experiments = ['exp1', 'exp2', 'exp3', 'exp4', 'exp5']

    all_rider_details = []

    for exp_name in experiments:
        rider_csv_path = os.path.join(RESULTS_DIR, f'{exp_name}_rider_details.csv')
        if os.path.exists(rider_csv_path):
            try:
                df = pd.read_csv(rider_csv_path)
                df['experiment'] = exp_name
                all_rider_details.append(df)
            except Exception as e:
                print(f"Error loading data for {exp_name}: {e}")

    if all_rider_details:
        combined_df = pd.concat(all_rider_details, ignore_index=True)

        metrics_to_plot = [
            ('individual_utility', 'Individual Utility'),
            ('revenue', 'Unscaled Revenue'),
            ('cost', 'Unscaled Cost')
        ]

        axes_box = [fig.add_subplot(gs[2, i]) for i in range(3)] # Use the third row for boxplots

        for i, (metric, title) in enumerate(metrics_to_plot):
            if metric in combined_df.columns:
                sns.boxplot(x='experiment', y=metric, data=combined_df, ax=axes_box[i])
                axes_box[i].set_title(title, fontsize=12)
                axes_box[i].set_xlabel('Experiment', fontsize=10)
                axes_box[i].set_ylabel(metric.replace('_', ' ').title(), fontsize=10)
                axes_box[i].tick_params(axis='x', rotation=45, labelsize=9)
                axes_box[i].tick_params(axis='y', labelsize=9)
                axes_box[i].grid(axis='y', linestyle='--', alpha=0.7)
            else:
                axes_box[i].set_title(f"{title} (Data Missing)", fontsize=12)
                axes_box[i].set_xlabel('Experiment', fontsize=10)
                axes_box[i].set_ylabel(metric.replace('_', ' ').title(), fontsize=10)
                axes_box[i].tick_params(axis='x', rotation=45, labelsize=9)
                axes_box[i].tick_params(axis='y', labelsize=9)

# --- Main plotting function to combine all figures ---
def main():
    # Create a figure and a 3x3 GridSpec for the 9-panel layout
    # The last column of the second row will be used for the colorbar of the time heatmaps
    # The last column of the third row will be empty
    fig = plt.figure(figsize=(18, 18)) # Adjust figure size as needed
    gs = fig.add_gridspec(3, 4, width_ratios=[1, 1, 1, 0.1], height_ratios=[1, 1, 1]) # 3 rows, 4 columns, last column narrow for colorbar

    # Plot Keyword Heatmap in the first row (3 subplots)
    plot_keyword_heatmap(fig, gs)

    # Plot Cumulative Time Heatmaps in the second row (3 subplots + 1 for colorbar)
    # You need to specify a valid CSV path for this. Using a placeholder for now.
    # IMPORTANT: Replace this with an actual path to a deliver_X_record.csv file
    # For example: r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    example_csv_path = r'D:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv'
    if os.path.exists(example_csv_path):
        plot_cumulative_time_heatmaps(fig, gs, example_csv_path)
    else:
        print(f"Warning: Cumulative time heatmap data file not found at {example_csv_path}. Skipping this plot.")
        # Add placeholder axes if the plot is skipped to maintain layout
        for i in range(3):
            ax = fig.add_subplot(gs[1, i])
            ax.text(0.5, 0.5, "Data Missing for Time Heatmaps", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=10)
            ax.set_title('Cumulative Time Heatmaps', fontsize=10)
            ax.axis('off')
        fig.add_subplot(gs[1, 3]).axis('off') # Hide colorbar axis

    # Plot Boxplots in the third row (3 subplots)
    plot_boxplots(fig, gs)

    plt.suptitle('Combined Experiment Analysis Plots', fontsize=20, y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.96]) # Adjust rect to make space for suptitle

    combined_output_path = os.path.join(output_dir, 'combined_9x9_figure_for_paper.png')
    plt.savefig(combined_output_path, dpi=300)
    plt.close(fig)
    print(f"Combined 9-panel figure saved to {combined_output_path}")

if __name__ == "__main__":
    main()