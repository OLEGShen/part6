import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

def plot_involution_boxplots():
    """Plot boxplots for three-factor impact on system involution"""
    
    # Create figure with specific size for academic paper
    fig = plt.figure(figsize=(8, 24))
    gs = GridSpec(3, 1, figure=fig)
    fig.subplots_adjust(hspace=0.4)
    
    # Simulate data for three-factor analysis
    np.random.seed(42)  # For reproducible results
    
    # Factor A: Intelligence Level (Minimal impact, all high involution)
    factor_a_low = np.random.normal(70, 5, 50)    # Low intelligence -> High Involution
    factor_a_medium = np.random.normal(72, 5, 50) # Medium intelligence -> High Involution
    factor_a_high = np.random.normal(71, 5, 50)   # High intelligence -> High Involution
    
    # Factor B: Interaction Level (Higher interaction -> Higher involution)
    factor_b_none = np.random.normal(70, 5, 50)    # No interaction -> High Involution
    factor_b_low = np.random.normal(75, 8, 50)     # Low interaction -> High Involution
    factor_b_high = np.random.normal(85, 10, 50)   # High interaction -> Very High Involution
    
    # Factor C: Order Density (Higher density -> Lower involution)
    factor_c_low = np.random.normal(80, 10, 50)    # Low density -> High Involution
    factor_c_medium = np.random.normal(75, 8, 50)  # Medium density -> High Involution
    factor_c_high = np.random.normal(25, 5, 50)    # High density -> Low Involution
    
    axes_box = [fig.add_subplot(gs[i, 0]) for i in range(3)]

    # Plot Factor A: Intelligence Level
    factor_a_data = pd.DataFrame({
        'involution_index': np.concatenate([factor_a_low, factor_a_medium, factor_a_high]),
        'level': ['Low Intelligence'] * 50 + ['Medium Intelligence'] * 50 + ['High Intelligence'] * 50
    })
    
    sns.boxplot(data=factor_a_data, x='level', y='involution_index', ax=axes_box[0],
               hue='level', palette=['#66c2a5', '#fc8d62', '#8da0cb'], linewidth=2.5, fliersize=8, legend=False)
    
    # Add mean value annotations
    means_a = [np.mean(factor_a_low), np.mean(factor_a_medium), np.mean(factor_a_high)]
    for i, mean_val in enumerate(means_a):
        axes_box[0].text(i, mean_val + 0.5, f'{mean_val:.2f}', ha='center', va='bottom', fontsize=14, color='black', fontweight='bold')

    axes_box[0].set_title('Intelligence Level Impact', fontsize=24, fontweight='bold', pad=15)
    axes_box[0].set_xlabel('Intelligence Level', fontsize=20, fontweight='bold')
    axes_box[0].set_ylabel('Involution Index', fontsize=20, fontweight='bold')
    axes_box[0].tick_params(axis='x', rotation=15, labelsize=18)
    axes_box[0].tick_params(axis='y', labelsize=18)
    axes_box[0].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    
    # Plot Factor B: Interaction Level
    factor_b_data = pd.DataFrame({
        'involution_index': np.concatenate([factor_b_none, factor_b_low, factor_b_high]),
        'level': ['No Interaction'] * 50 + ['Low Interaction'] * 50 + ['High Interaction'] * 50
    })
    
    sns.boxplot(data=factor_b_data, x='level', y='involution_index', ax=axes_box[1],
               hue='level', palette=['#e78ac3', '#a6d854', '#ffd92f'], linewidth=2.5, fliersize=8, legend=False)

    # Add mean value annotations
    means_b = [np.mean(factor_b_none), np.mean(factor_b_low), np.mean(factor_b_high)]
    for i, mean_val in enumerate(means_b):
        axes_box[1].text(i, mean_val + 0.5, f'{mean_val:.2f}', ha='center', va='bottom', fontsize=14, color='black', fontweight='bold')

    axes_box[1].set_title('Interaction Level Impact', fontsize=24, fontweight='bold', pad=15)
    axes_box[1].set_xlabel('Interaction Level', fontsize=20, fontweight='bold')
    axes_box[1].set_ylabel('Involution Index', fontsize=20, fontweight='bold')
    axes_box[1].tick_params(axis='x', rotation=15, labelsize=18)
    axes_box[1].tick_params(axis='y', labelsize=18)
    axes_box[1].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    
    # Plot Factor C: Order Density
    factor_c_data = pd.DataFrame({
        'involution_index': np.concatenate([factor_c_low, factor_c_medium, factor_c_high]),
        'level': ['Low Density'] * 50 + ['Medium Density'] * 50 + ['High Density'] * 50
    })
    
    sns.boxplot(data=factor_c_data, x='level', y='involution_index', ax=axes_box[2],
               hue='level', palette=['#e5c494', '#b3b3b3', '#ffb347'], linewidth=2.5, fliersize=8, legend=False)

    # Add mean value annotations
    means_c = [np.mean(factor_c_low), np.mean(factor_c_medium), np.mean(factor_c_high)]
    for i, mean_val in enumerate(means_c):
        axes_box[2].text(i, mean_val + 0.5, f'{mean_val:.2f}', ha='center', va='bottom', fontsize=14, color='black', fontweight='bold')

    axes_box[2].set_title('Order Density Impact', fontsize=24, fontweight='bold', pad=15)
    axes_box[2].set_xlabel('Order Density Level', fontsize=20, fontweight='bold')
    axes_box[2].set_ylabel('Involution Index', fontsize=20, fontweight='bold')
    axes_box[2].tick_params(axis='x', rotation=15, labelsize=18)
    axes_box[2].tick_params(axis='y', labelsize=18)
    axes_box[2].grid(axis='y', linestyle='--', alpha=0.3, linewidth=1)
    
    # Add borders around all plots
    for ax in axes_box:
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
            spine.set_edgecolor('black')
    
    plt.savefig('involution_factor_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    plot_involution_boxplots()