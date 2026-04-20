import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# --- Configuration ---
CSV_FILE_PATH = os.path.join('analysis_results', 'experiments_summary_corrected.csv')
OUTPUT_DIR = 'analysis_results'
OUTPUT_FILENAME = 'experiment_performance_tree' # Changed filename for tree plot
METRIC_COLUMN = 'system_utility' # Column to use for performance evaluation

# Ensure output directory exists
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- Functions ---
def categorize_performance(utility, q1, q3):
    """Categorizes performance based on quantiles."""
    if utility >= q3:
        return 'High Performance'
    elif utility >= q1:
        return 'Medium Performance'
    else:
        return 'Low Performance'

def create_performance_tree_plot(data):
    """Creates a tree-like plot visualizing experiment performance using Matplotlib."""
    fig, ax = plt.subplots(figsize=(15, 8))
    ax.set_title('Experiment Performance Tree based on System Utility', fontsize=16)
    ax.axis('off') # Hide axes

    categories = ['Low Performance', 'Medium Performance', 'High Performance']
    colors = {'High Performance': 'lightgreen', 'Medium Performance': 'yellow', 'Low Performance': 'lightcoral'}

    # Define positions
    y_cat = 0.9
    y_exp = 0.6
    x_spacing_cat = 0.3
    x_start_cat = (1 - (len(categories) - 1) * x_spacing_cat) / 2

    cat_positions = {}
    for i, category in enumerate(categories):
        x_cat = x_start_cat + i * x_spacing_cat
        cat_positions[category] = (x_cat, y_cat)
        ax.text(x_cat, y_cat, category, ha='center', va='center', fontsize=12,
                bbox=dict(boxstyle='round,pad=0.5', fc=colors.get(category, 'grey'), alpha=0.8))

    # Sort data for consistent plotting order within categories
    data = data.sort_values(by=['category', METRIC_COLUMN], ascending=[True, True])

    all_exp_x = [] # To adjust x-limits later

    for category in categories:
        category_data = data[data['category'] == category]
        if not category_data.empty:
            cat_x, cat_y = cat_positions[category]
            num_exp = len(category_data)
            x_spacing_exp = 0.1 # Adjust spacing between experiments within a category
            # Center experiments under the category node
            x_start_exp = cat_x - (num_exp - 1) * x_spacing_exp / 2

            for i, (_, row) in enumerate(category_data.iterrows()):
                exp_x = x_start_exp + i * x_spacing_exp
                exp_y = y_exp
                all_exp_x.append(exp_x)
                label = f"{row['experiment']}\nUtility: {row[METRIC_COLUMN]:.2f}"
                ax.text(exp_x, exp_y, label, ha='center', va='center', fontsize=9,
                        bbox=dict(boxstyle='round,pad=0.3', fc=colors.get(category, 'lightgrey'), alpha=0.6))
                # Draw connecting line
                ax.plot([cat_x, exp_x], [y_cat - 0.05, exp_y + 0.05], 'grey', linestyle='-', linewidth=1)

    # Adjust plot limits
    if all_exp_x:
        ax.set_xlim(min(all_exp_x) - 0.1, max(all_exp_x) + 0.1)
    ax.set_ylim(y_exp - 0.1, y_cat + 0.1)

    plt.tight_layout()
    return fig

# --- Main Execution ---
if __name__ == "__main__":
    print(f"Reading data from: {CSV_FILE_PATH}")
    try:
        df = pd.read_csv(CSV_FILE_PATH)
    except FileNotFoundError:
        print(f"Error: CSV file not found at {CSV_FILE_PATH}")
        exit(1)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        exit(1)

    # Validate data
    if METRIC_COLUMN not in df.columns:
        print(f"Error: Metric column '{METRIC_COLUMN}' not found in the CSV.")
        exit(1)
    if df[METRIC_COLUMN].isnull().any():
        print(f"Warning: Found NaN values in '{METRIC_COLUMN}'. Dropping rows with NaN.")
        df.dropna(subset=[METRIC_COLUMN], inplace=True)
    if df.empty:
        print("Error: No valid data found after handling NaNs.")
        exit(1)

    # Calculate quantiles for categorization (e.g., 33rd and 66th percentiles)
    q1 = df[METRIC_COLUMN].quantile(0.33)
    q3 = df[METRIC_COLUMN].quantile(0.66)
    print(f"Performance Thresholds ({METRIC_COLUMN}): Low < {q1:.2f} <= Medium < {q3:.2f} <= High")

    # Categorize experiments
    df['category'] = df[METRIC_COLUMN].apply(lambda x: categorize_performance(x, q1, q3))

    print("\nCategorized Experiments:")
    print(df[['experiment', METRIC_COLUMN, 'category']])

    # Create and save the performance tree plot
    print("\nGenerating performance tree plot...")
    performance_fig = create_performance_tree_plot(df)

    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME + '.png')
    try:
        performance_fig.savefig(output_path)
        print(f"Performance tree plot saved successfully to {output_path}")
    except Exception as e:
        print(f"Error saving the performance chart: {e}")
        exit(1)
    finally:
        plt.close(performance_fig) # Close the figure to free memory