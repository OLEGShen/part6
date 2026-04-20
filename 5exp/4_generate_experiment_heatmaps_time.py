import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# --- Configuration ---
# IMPORTANT: Specify the path to your single CSV file
TARGET_CSV_FILE_PATH = r'd:\study\codes\forPartSix\5exp\exp1\deliver_1_record.csv' # EXAMPLE PATH - CHANGE THIS
TIME_COLUMN_NAME = 'time'  # Name of the column representing time in your CSV
                           # Ensure this column is numeric (e.g., seconds).

OUTPUT_DIR_CUMULATIVE = r'd:\study\codes\forPartSix\analysis_results\cumulative_time_heatmaps'
os.makedirs(OUTPUT_DIR_CUMULATIVE, exist_ok=True)

N_CUMULATIVE_POINTS = 3  # Number of cumulative time points to plot
N_BINS = 10              # Number of bins for x and y spatial axes (e.g., 25x25 grid)
COLOR_MAP = "Blues"      # 使用蓝色系的颜色映射，更适合学术论文

def generate_cumulative_time_point_heatmaps(csv_path, time_col_name):
    print(f"Starting generation of cumulative time-point heatmaps for: {csv_path}")

    # 1. Load Data from the single CSV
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
        print(f"Available columns are: {full_df.columns.tolist()}")
        return
    
    if 'x' not in full_df.columns or 'y' not in full_df.columns:
        print("Error: 'x' or 'y' column not found in the CSV.")
        return

    # 2. Preprocess Data
    try:
        full_df[time_col_name] = pd.to_numeric(full_df[time_col_name], errors='raise')
    except ValueError:
        print(f"Error: Time column '{time_col_name}' could not be converted to numeric.")
        return # Or add datetime parsing logic here
        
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

    # 3. Define Cumulative Time Points and Prepare Cumulative DataFrames
    min_time = full_df[time_col_name].min()
    max_time = full_df[time_col_name].max()
    
    cumulative_datasets = [] # List to hold (DataFrame_cumulative, time_cutoff_value)
    time_cutoff_points = []

    if min_time == max_time:
        print("Warning: All timestamps are the same. Plotting all data as a single cumulative point.")
        time_cutoff_points = [max_time]
        actual_n_cumulative_points = 1
    else:
        for i in range(1, N_CUMULATIVE_POINTS + 1):
            # Calculate time cutoffs as percentages of the total duration
            cutoff = min_time + (i / N_CUMULATIVE_POINTS) * (max_time - min_time)
            # Ensure the last cutoff is precisely max_time to include all data
            if i == N_CUMULATIVE_POINTS:
                cutoff = max_time
            time_cutoff_points.append(cutoff)
        actual_n_cumulative_points = N_CUMULATIVE_POINTS

    for t_cutoff in time_cutoff_points:
        # Data includes all points from min_time up to and including t_cutoff
        df_cumulative = full_df[full_df[time_col_name] <= t_cutoff].copy()
        cumulative_datasets.append((df_cumulative, t_cutoff))

    # 4. Determine Global Spatial Ranges for consistent binning (from the full scaled dataset)
    global_x_min = full_df['x_scaled'].min()
    global_x_max = full_df['x_scaled'].max()
    global_y_min = full_df['y_scaled'].min()
    global_y_max = full_df['y_scaled'].max()

    if global_x_min == global_x_max: global_x_max += 1e-6
    if global_y_min == global_y_max: global_y_max += 1e-6

    x_bin_edges = np.linspace(global_x_min, global_x_max, N_BINS + 1)
    y_bin_edges = np.linspace(global_y_min, global_y_max, N_BINS + 1)

    # 5. Prepare heatmap data for each cumulative point and find global max count
    heatmap_counts_list = []
    max_count_across_all = 0

    for df_cumulative, _ in cumulative_datasets:
        if df_cumulative.empty or df_cumulative[['x_scaled', 'y_scaled']].isnull().all().all():
            heatmap_counts_list.append(np.zeros((N_BINS, N_BINS))) # Empty data for this cutoff
            continue
        
        counts, _, _ = np.histogram2d(df_cumulative['x_scaled'].values, df_cumulative['y_scaled'].values, bins=[x_bin_edges, y_bin_edges])
        counts = counts.T # Transpose for heatmap (rows=y, cols=x)
        heatmap_counts_list.append(counts)
        if counts.size > 0: # Ensure counts is not empty
            current_max = np.max(counts)
            if current_max > max_count_across_all:
                max_count_across_all = current_max
    
    if max_count_across_all == 0: # If all data results in zero counts
        print("All heatmap counts for cumulative points are zero. Plots may be blank.")
        max_count_across_all = 1 # Avoid vmin=vmax=0 for colorbar, ensuring it can draw

    # 6. Create subplots and plot heatmaps
    nrows, ncols = 2, 3 
    if actual_n_cumulative_points <= 3: nrows = 1
    if actual_n_cumulative_points == 1: ncols = 1
    elif actual_n_cumulative_points == 2: ncols = 2
    # Ensure ncols is at least 1 if actual_n_cumulative_points > 0
    if actual_n_cumulative_points > 0 and actual_n_cumulative_points <=3 : ncols = actual_n_cumulative_points


    fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(ncols * 4.5, nrows * 4))
    # Ensure axes_flat is always an array, even for single subplot
    axes_flat = np.array(axes).flatten() if isinstance(axes, np.ndarray) else [axes]


    norm = plt.Normalize(vmin=0, vmax=max_count_across_all)
    sm = plt.cm.ScalarMappable(cmap=COLOR_MAP, norm=norm)
    sm.set_array([])

    for i in range(actual_n_cumulative_points):
        ax = axes_flat[i]
        counts = heatmap_counts_list[i]
        _, t_cutoff = cumulative_datasets[i]
        
        # Format time for title (show original time if min_time was not 0)
        time_label = f"{t_cutoff:.1f}"
        if min_time != 0: # If original times were not starting from 0
             time_label = f"{t_cutoff:.1f} (orig. time)"


        cumulative_title = f"Cumulative up to T={time_label}"
        if actual_n_cumulative_points == 1 and min_time == max_time:
             cumulative_title = f"All Data at T={min_time:.1f}"


        if counts is None or np.sum(counts) == 0 : # Check if all counts are zero
            ax.text(0.5, 0.5, "No Data", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, fontsize=9)
            ax.set_title(f'{cumulative_title}\n(No Data)', fontsize=10)
        else:
            sns.heatmap(counts, ax=ax, cmap=COLOR_MAP,
                        vmin=0, vmax=max_count_across_all,
                        cbar=False, 
                        square=False, 
                        linewidths=.5, linecolor='lightgray',
                        xticklabels=False, yticklabels=False,
                        annot=False)  # 移除不支持的参数
            ax.set_aspect('equal', adjustable='box')
            ax.set_title(cumulative_title, fontsize=10)

    for j in range(actual_n_cumulative_points, nrows * ncols): # Hide unused subplots
        if j < len(axes_flat): # Check if index is within bounds of axes_flat
            axes_flat[j].axis('off')

    cbar_ax = fig.add_axes([0.93, 0.15, 0.015, 0.7])
    fig.colorbar(sm, cax=cbar_ax, label='Cumulative Activity Count')
    
    # 设置图表样式为白色背景
    plt.style.use('default')
    fig.patch.set_facecolor('white')
    for ax in axes_flat:
        ax.set_facecolor('white')
    
    base_filename = os.path.splitext(os.path.basename(csv_path))[0]
    fig.suptitle(f'Cumulative Activity for {base_filename}', fontsize=16, y=0.98)
    plt.subplots_adjust(left=0.05, right=0.90, top=0.90, bottom=0.05, wspace=0.3, hspace=0.45) # Increased hspace for titles

    output_filename = f'{base_filename}_cumulative_heatmaps_nbins{N_BINS}.png'
    output_path = os.path.join(OUTPUT_DIR_CUMULATIVE, output_filename)
    plt.savefig(output_path, dpi=300)
    plt.close(fig)
    print(f"Cumulative time-point heatmaps saved at {output_path}")

if __name__ == "__main__":
    if not os.path.exists(TARGET_CSV_FILE_PATH):
        print(f"FATAL: The target CSV file specified does not exist: {TARGET_CSV_FILE_PATH}")
        print("Please update the TARGET_CSV_FILE_PATH variable in the script.")
    else:
        generate_cumulative_time_point_heatmaps(TARGET_CSV_FILE_PATH, TIME_COLUMN_NAME)