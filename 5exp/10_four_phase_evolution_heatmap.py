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

# --- Function for Four-Phase Keyword Heatmap ---
def plot_four_phase_heatmap(fig):
    # Define Desires and Behaviors
    Desires_en = ['Rules Following', 'Anxiety', 'Maintain Income', 'Risk Aversion']
    behaviors_en = ['Order', 'Rest', 'Earn', 'No Earn']

    # Simulate Data for Four Phases
    data_phase1 = np.array([
        [0.4, 0.8, 0.3, 0.2],  # Rules Following (High Rest)
        [0.1, 0.1, 0.1, 0.1],  # Anxiety (Low)
        [0.6, 0.1, 0.7, 0.1],  # Maintain Income (Moderate Order/Earn)
        [0.1, 0.1, 0.1, 0.1]   # Risk Aversion (Low)
    ])
    df_phase1 = pd.DataFrame(data_phase1, index=Desires_en, columns=behaviors_en)

    data_phase2 = np.array([
        [0.3, 0.5, 0.2, 0.1],  # Rules Following (Lower)
        [0.7, 0.2, 0.8, 0.2],  # Anxiety (High Order/Earn)
        [0.7, 0.1, 0.8, 0.1],  # Maintain Income (High Order/Earn)
        [0.4, 0.1, 0.5, 0.1]   # Risk Aversion (Moderate Order/Earn)
    ])
    df_phase2 = pd.DataFrame(data_phase2, index=Desires_en, columns=behaviors_en)

    data_phase3 = np.array([
        [0.2, 0.3, 0.1, 0.1],  # Rules Following (Low)
        [0.4, 0.3, 0.5, 0.4],  # Anxiety (Moderate No Earn)
        [0.5, 0.2, 0.6, 0.3],  # Maintain Income (Moderate No Earn)
        [0.3, 0.2, 0.4, 0.3]   # Risk Aversion (Moderate No Earn)
    ])
    df_phase3 = pd.DataFrame(data_phase3, index=Desires_en, columns=behaviors_en)

    data_phase4 = np.array([
        [0.1, 0.2, 0.1, 0.1],  # Rules Following (Very Low)
        [0.2, 0.6, 0.3, 0.5],  # Anxiety (High Rest/No Earn)
        [0.3, 0.4, 0.4, 0.4],  # Maintain Income (Shift to Rest/No Earn)
        [0.2, 0.3, 0.2, 0.3]   # Risk Aversion (Low)
    ])
    df_phase4 = pd.DataFrame(data_phase4, index=Desires_en, columns=behaviors_en)

    datasets = [df_phase1, df_phase2, df_phase3, df_phase4]
    titles = ['Phase 1: Initial', 'Phase 2: Mid', 'Phase 3: End', 'Phase 4: Burnout']

    all_data = np.concatenate([d.values.flatten() for d in datasets])
    vmin = np.min(all_data)
    vmax = np.max(all_data)
    cmap = "Blues"

    gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 0.08], hspace=0.3, wspace=0.2)

    axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), 
            fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]

    for i, (df, title, ax) in enumerate(zip(datasets, titles, axes)):
        sns.heatmap(
            df,
            ax=ax,
            annot=True,
            fmt=".2f",
            cmap=cmap,
            linewidths=1.0,
            linecolor='white',
            vmin=vmin,
            vmax=vmax,
            cbar=False,
            square=True,
            annot_kws={'size': 16, 'weight': 'bold'}
        )
        ax.set_title(title, fontsize=22, fontweight='bold', pad=15)
        ax.set_aspect('equal', adjustable='box')
        for spine in ax.spines.values():
            spine.set_linewidth(2)
            spine.set_edgecolor('black')

        if i % 2 == 0: # Left column
            ax.set_ylabel('Desire', fontsize=18, fontweight='bold')
            ax.tick_params(axis='y', rotation=0, labelsize=16)
        else: # Right column
            ax.set_ylabel('')
            ax.tick_params(axis='y', labelleft=False)

        if i // 2 == 1: # Bottom row
            ax.set_xlabel('Behavior', fontsize=18, fontweight='bold')
            ax.tick_params(axis='x', rotation=0, labelsize=16)
        else: # Top row
            ax.set_xlabel('')
            ax.tick_params(axis='x', labelbottom=False)

    # Add a dedicated subplot for the colorbar
    cbar_ax = fig.add_subplot(gs[:, 2])
    norm = plt.Normalize(vmin=vmin, vmax=vmax)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = fig.colorbar(sm, cax=cbar_ax, label='Correlation')
    cbar.ax.tick_params(labelsize=16)
    cbar.set_label('Correlation', fontsize=18, fontweight='bold')

# --- Main plotting function ---
def main():
    fig = plt.figure(figsize=(18, 16))

    plot_four_phase_heatmap(fig)

    plt.suptitle('Four-Phase Behavioral Dynamics Evolution', 
                 fontsize=28, fontweight='bold', y=0.95)

    # Save as PNG and PDF
    output_path_png = os.path.join(output_dir, 'four_phase_evolution_heatmap.png')
    output_path_pdf = os.path.join(output_dir, 'four_phase_evolution_heatmap.pdf')
    
    plt.savefig(output_path_png, dpi=300, bbox_inches='tight', facecolor='white')
    plt.savefig(output_path_pdf, dpi=300, bbox_inches='tight', facecolor='white')
    
    plt.close(fig)
    print(f"Four-phase heatmap saved to {output_path_png} and {output_path_pdf}")

if __name__ == "__main__":
    main()