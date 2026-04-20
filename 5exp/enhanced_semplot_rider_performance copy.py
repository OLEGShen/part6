import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

plt.rcParams['font.sans-serif'] = ['Times New Roman']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 14  # Base font size

# Create directed graph
G = nx.DiGraph()

# Node definitions (English) - Four-layer structure
nodes = {
    # Layer 1: Control Variables (调控变量)
    'A': 'Rider Intelligence',
    'B': 'Interaction Mode', 
    'C': 'Order Variation',
    
    # Layer 2: Desire (意图)
    'D': 'Risk Aversion',
    'E': 'Anxiety',
    'F': 'Imitation Tendency',
    
    # Layer 3: Behaviors (行为)
    'G': 'Area Selection',
    'H': 'Working Hours',
    'I': 'Order Strategy',
    
    # Layer 4: Performance (绩效)
    'Y': 'Performance'
}

# Node positions (compact layout for four-layer aesthetics)
pos = {
    # Layer 1: Control Variables (compact spacing)
    'A': (1.0, 0),    # 骑手智能
    'B': (2.5, 0),    # 交互方式
    'C': (4.0, 0),    # 订单变化
    
    # Layer 2: Desire (compact offset)
    'D': (1.0, 1.5),  # 风险规避
    'E': (2.5, 1.5),  # 焦虑
    'F': (4.0, 1.5),  # 模仿倾向
    
    # Layer 3: Behaviors (compact layout)
    'G': (1.0, 3.0),  # 接单地区选择
    'H': (2.5, 3.0),  # 工作时间调整
    'I': (4.0, 3.0),  # 接单策略
    
    # Layer 4: Performance (centered)
    'Y': (2.5, 4.5)   # 绩效
}

# Add nodes
for n, label in nodes.items():
    G.add_node(n, label=label)

# Add directed edges with effect size (standardized regression coefficients)
# (source, target, coefficient, significance)
edges = [
    # Layer 1 -> Layer 2: Control Variables -> Desire
    ('A', 'D', 0.25, '**'),   # Rider Intelligence -> Risk Aversion
    ('A', 'E', 0.15, '*'),    # Rider Intelligence -> Anxiety
    ('A', 'F', 0.10, 'n.s.'), # Rider Intelligence -> Imitation
    
    ('B', 'D', 0.35, '***'),  # Interaction Mode -> Risk Aversion
    ('B', 'E', 0.40, '***'),  # Interaction Mode -> Anxiety
    ('B', 'F', 0.30, '**'),   # Interaction Mode -> Imitation
    
    ('C', 'D', 0.20, '*'),    # Order Variation -> Risk Aversion
    ('C', 'E', 0.45, '***'),  # Order Variation -> Anxiety
    ('C', 'F', 0.15, '*'),    # Order Variation -> Imitation
    
    # Layer 2 -> Layer 3: Desire -> Behaviors
    ('D', 'G', 0.30, '**'),   # Risk Aversion -> Area Selection
    ('D', 'H', 0.25, '**'),   # Risk Aversion -> Working Hours
    ('D', 'I', 0.35, '***'),  # Risk Aversion -> Order Strategy
    
    ('E', 'G', 0.20, '*'),    # Anxiety -> Area Selection
    ('E', 'H', 0.40, '***'),  # Anxiety -> Working Hours
    ('E', 'I', 0.15, '*'),    # Anxiety -> Order Strategy
    
    ('F', 'G', 0.25, '**'),   # Imitation -> Area Selection
    ('F', 'H', 0.20, '*'),    # Imitation -> Working Hours
    ('F', 'I', 0.30, '**'),   # Imitation -> Order Strategy
    
    # Layer 3 -> Layer 4: Behaviors -> Performance
    ('G', 'Y', 0.35, '***'),  # Area Selection -> Performance
    ('H', 'Y', 0.40, '***'),  # Working Hours -> Performance
    ('I', 'Y', 0.30, '**'),   # Order Strategy -> Performance
    
    # Direct effects (Layer 1 -> Layer 4)
    ('A', 'Y', 0.05, 'n.s.'), # Direct effect: Intelligence -> Performance
    ('B', 'Y', 0.15, '*'),    # Direct effect: Interaction -> Performance
    ('C', 'Y', 0.10, 'n.s.')  # Direct effect: Order Variation -> Performance
]

for src, tgt, coef, sig in edges:
    G.add_edge(src, tgt, coef=coef, sig=sig)

fig, ax = plt.subplots(figsize=(12, 9))  # 增大画布以适应四层结构

# Define colors and sizes for different node layers (Cool tone palette)
layer1_color = '#E3F2FD'  # Light Blue - Control Variables
layer2_color = '#E8F5E8'  # Light Mint - Desire
layer3_color = '#F3E5F5'  # Light Purple - Behaviors
layer4_color = '#E0F2F1'  # Light Teal - Performance

layer1_size = 1800
layer2_size = 1600
layer3_size = 1600
layer4_size = 2000

node_edge_color_val = '#666666'  # 深灰色边框
node_text_color = '#222222'

for n_key in G.nodes():
    x, y = pos[n_key]
    if n_key in ['A', 'B', 'C']:
        fill_color = layer1_color
        node_size = layer1_size
    elif n_key in ['D', 'E', 'F']:
        fill_color = layer2_color
        node_size = layer2_size
    elif n_key in ['G', 'H', 'I']:
        fill_color = layer3_color
        node_size = layer3_size
    elif n_key == 'Y':
        fill_color = layer4_color
        node_size = layer4_size
    else:
        fill_color = '#E0E0E0'  # Default light grey
        node_size = 1500

    ax.scatter(x, y, s=node_size, c=fill_color, edgecolors=node_edge_color_val, zorder=3, linewidths=1.5)
    ax.text(x, y, nodes[n_key], fontsize=14, ha='center', va='center', zorder=4, fontweight='normal', color=node_text_color)

# Draw edges with effect size labels - Cool tone color scheme
sig_color_l1_l2 = '#1976D2'    # Deep Blue for Layer 1->2
sig_color_l2_l3 = '#388E3C'    # Deep Green for Layer 2->3  
sig_color_l3_l4 = '#7B1FA2'    # Deep Purple for Layer 3->4
sig_color_direct = '#00695C'   # Deep Teal for direct effects
ns_color = '#757575'           # Grey (Non-significant paths)

for src, tgt, coef, sig in edges:
    x0, y0 = pos[src]
    x1, y1 = pos[tgt]

    # Determine edge style based on significance and layer connection
    current_lw = 1.5
    current_alpha = 0.8
    text_fontweight = 'normal'
    
    # Determine color based on layer connection
    if src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:  # Layer 1->2
        layer_color = sig_color_l1_l2
        text_color_val = sig_color_l1_l2
    elif src in ['D', 'E', 'F'] and tgt in ['G', 'H', 'I']:  # Layer 2->3
        layer_color = sig_color_l2_l3
        text_color_val = sig_color_l2_l3
    elif src in ['G', 'H', 'I'] and tgt == 'Y':  # Layer 3->4
        layer_color = sig_color_l3_l4
        text_color_val = sig_color_l3_l4
    elif src in ['A', 'B', 'C'] and tgt == 'Y':  # Direct effects
        layer_color = sig_color_direct
        text_color_val = sig_color_direct
    else:
        layer_color = sig_color_l1_l2  # Default
        text_color_val = sig_color_l1_l2

    if sig == 'n.s.':
        current_color = ns_color
        text_color_val = '#757575'
        current_linestyle = '--'
        current_alpha = 0.6
    else:
        current_color = layer_color
        if sig == '***':
            current_lw = 2.8
        elif sig == '**':
            current_lw = 2.2
        else:  # '*'
            current_lw = 1.8
        current_alpha = 0.9
        text_fontweight = 'bold'
        current_linestyle = '-'

    # Determine connection style for curved arrows
    connectionstyle = "arc3,rad=0.05"
    
    # Special handling for different layer connections
    if src in ['A', 'B', 'C'] and tgt == 'Y':  # Direct effects
        connectionstyle = "arc3,rad=0.4"

    ax.annotate('', xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.8', 
                               connectionstyle=connectionstyle,
                               color=current_color, lw=current_lw, alpha=current_alpha,
                               linestyle=current_linestyle,
                               shrinkA=35, shrinkB=35),
                zorder=2)

    # Place coefficient label at midpoint
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    
    # Adjust label position for curved connections
    if connectionstyle != "arc3,rad=0":
        if src in ['A', 'B', 'C'] and tgt == 'Y':  # Direct effects
            if src == 'A':
                xm, ym = xm - 0.3, ym + 0.2
            elif src == 'C':
                xm, ym = xm + 0.3, ym + 0.2
            else:  # src == 'B'
                xm, ym = xm, ym + 0.3
        else:
            xm, ym = xm + 0.15, ym + 0.1

    label = f"{coef:+.2f} {sig}"
    ax.text(xm, ym, label, fontsize=12, color=text_color_val, ha='center', va='center', 
            alpha=current_alpha, fontweight=text_fontweight,
            bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=0.3))

# Add academic-style highlight box for Desire layer
intention_box = mpatches.FancyBboxPatch((0.6, 1.0), 3.8, 1.0, 
                                       boxstyle="round,pad=0.05",
                                       linewidth=2, 
                                       edgecolor='#D32F2F', 
                                       facecolor='none', 
                                       alpha=0.7, 
                                       linestyle='--',
                                       zorder=1)
ax.add_patch(intention_box)

# Add layer labels with academic styling (Cool tones)
ax.text(0.2, 0, 'Control\nVariables', fontsize=14, ha='center', va='center', 
        fontweight='bold', color='#1976D2', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#1976D2', alpha=0.8))
ax.text(0.2, 1.5, 'Desire', fontsize=14, ha='center', va='center', 
        fontweight='bold', color='red', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='red', alpha=0.8))
ax.text(0.2, 3.0, 'Behaviors', fontsize=14, ha='center', va='center', 
        fontweight='bold', color='#7B1FA2', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#7B1FA2', alpha=0.8))
ax.text(0.2, 4.5, 'Performance', fontsize=14, ha='center', va='center', 
        fontweight='bold', color='#00695C', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#00695C', alpha=0.8))

# Remove axis and set limits (Compact layout)
ax.set_xlim(-0.2, 5.2)
ax.set_ylim(-0.5, 5.5)
ax.axis('off')

# Title
plt.title('Enhanced SEM Network: Four-Layer Model of Rider Performance\n'
          'Control Variables → Desire → Behaviors → Performance', 
          fontsize=16, pad=25, fontweight='bold', color='#333333', fontname='Times New Roman')

# Add legend for significance levels
# Create comprehensive legend (Cool tones)
legend_elements = [
    plt.Line2D([0], [0], color='#1976D2', lw=2.5, label='Control → Desire'),
    plt.Line2D([0], [0], color='#388E3C', lw=2.5, label='Desire → Behaviors'),
    plt.Line2D([0], [0], color='#7B1FA2', lw=2.5, label='Behaviors → Performance'),
    plt.Line2D([0], [0], color='#00695C', lw=2.5, label='Direct Effects'),
    plt.Line2D([0], [0], color='black', lw=0, label=''),  # Spacer
    plt.Line2D([0], [0], color='black', lw=2.8, label='*** p < 0.001'),
    plt.Line2D([0], [0], color='black', lw=2.2, label='** p < 0.01'),
    plt.Line2D([0], [0], color='black', lw=1.8, label='* p < 0.05'),
    plt.Line2D([0], [0], color=ns_color, lw=1.5, linestyle='--', label='n.s. p ≥ 0.05')
]
ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(0.98, 0.98), 
          fontsize=12, frameon=True, fancybox=True, shadow=True, prop={'family':'Times New Roman'},
          title='Path Types & Significance', title_fontsize=12)

plt.tight_layout(pad=2.0)

# Save the enhanced SEM plot
output_filename = 'analysis_results/enhanced_semplot_rider_performance.png'
plt.savefig(output_filename, dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

print(f'Enhanced four-layer SEM network graph saved to {output_filename}')
print('\nModel Structure:')
print('Layer 1 (Control): Rider Intelligence, Interaction Mode, Order Variation')
print('Layer 2 (Desire): Risk Aversion, Anxiety, Imitation Tendency')
print('Layer 3 (Behaviors): Area Selection, Working Hours, Order Strategy')
print('Layer 4 (Performance): Overall Performance')
print('\nKey Pathways:')
print('- Interaction Mode & Order Variation → Risk Aversion & Anxiety → Behavioral Changes → Performance')
print('- Direct effects from control variables to performance are minimal')
print('- Mediation through Desire and behaviors explains most variance')