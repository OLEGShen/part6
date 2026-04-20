import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 28 # Base font size (14 * 2)

# Create directed graph
G = nx.DiGraph()

# Node definitions (English)
nodes = {
    'A': 'Rider Intelligence',
    'B': 'Interaction Mode',
    'C': 'Order Variation',
    'D': 'Anxiety', # New node
    'E': 'Imitation', # New node
    'F': 'Risk Aversion', # New node
    'Y': 'Performance'
}

# Node positions (manual layout for aesthetics)
pos = {
    'A': (1, 0),      # 第一层：骑手智能
    'B': (2.5, 0),    # 第一层：交互方式
    'C': (4, 0),      # 第一层：订单变化
    'D': (1, 1.8),    # 第二层：焦虑
    'E': (2.5, 1.8),  # 第二层：模仿
    'F': (4, 1.8),    # 第二层：风险规避
    'Y': (2.5, 3.6)   # 顶层：效能
}

# Add nodes
for n, label in nodes.items():
    G.add_node(n, label=label)

# Add directed edges with effect size (e.g., standardized regression coefficients)
# (source, target, coefficient, significance)
edges = [
    ('A', 'Y', 0.05, 'n.s.'),
    ('B', 'Y', 0.42, '***'),
    ('C', 'Y', 0.37, '**'),
    # Removed edges between nodes in the same layer
    # Add edges from input variables to new mental state nodes (placeholder values)
    ('A', 'D', 0.1, 'n.s.'), # Example: Rider Intelligence -> Anxiety
    ('B', 'D', 0.2, '*'),   # Example: Interaction Mode -> Anxiety
    ('C', 'D', 0.3, '**'),  # Example: Order Variation -> Anxiety
    ('A', 'E', 0.15, '*'),  # Example: Rider Intelligence -> Imitation
    ('B', 'E', 0.25, '**'), # Example: Interaction Mode -> Imitation
    ('C', 'E', 0.05, 'n.s.'),# Example: Order Variation -> Imitation
    ('A', 'F', 0.2, '**'),  # Example: Rider Intelligence -> Risk Aversion
    ('B', 'F', 0.1, 'n.s.'),# Example: Interaction Mode -> Risk Aversion
    ('C', 'F', 0.15, '*'),  # Example: Order Variation -> Risk Aversion
    # Add edges from new mental state nodes to Performance (placeholder values)
    ('D', 'Y', 0.3, '**'),  # Example: Anxiety -> Performance
    ('E', 'Y', 0.2, '*'),   # Example: Imitation -> Performance
    ('F', 'Y', -0.1, 'n.s.') # Example: Risk Aversion -> Performance
]

# Removed edges between nodes in the same layer: ('B', 'A') and ('C', 'B')

for src, tgt, coef, sig in edges:
    G.add_edge(src, tgt, coef=coef, sig=sig)

fig, ax = plt.subplots(figsize=(10, 7)) # 调整画布比例，适合纵向分层

# Draw nodes
# Define colors and sizes for different node layers
layer1_color = '#B0B7C3' # 柔和灰蓝色
layer2_color = '#B7C3B0' # 柔和灰绿色
output_color = '#C3B0B0' # 柔和灰红色

layer1_size = 1800
layer2_size = 1500
output_size = 2000

node_edge_color_val = '#888888' # 深灰色边框
node_text_color = '#222222'

for n_key in G.nodes():
    x, y = pos[n_key]
    if n_key in ['A', 'B', 'C']:
        fill_color = layer1_color
        node_size = layer1_size
    elif n_key in ['D', 'E', 'F']:
        fill_color = layer2_color
        node_size = layer2_size
    elif n_key == 'Y':
        fill_color = output_color
        node_size = output_size
    else:
        fill_color = '#E0E0E0' # Default light grey
        node_size = 1500

    ax.scatter(x, y, s=node_size, c=fill_color, edgecolors=node_edge_color_val, zorder=3, linewidths=1.5)
    ax.text(x, y, nodes[n_key], fontsize=28, ha='center', va='center', zorder=4, fontweight='normal', color=node_text_color)

# Draw edges with effect size labels
sig_color_layer1 = '#495A7A' # 深灰蓝（显著路径）
sig_color_layer2 = '#4A7A49' # 深灰绿（显著路径）
ns_color_layer1 = '#B0B7C3' # 柔和灰蓝（非显著路径）
ns_color_layer2 = '#B7C3B0' # 柔和灰绿（非显著路径）
edge_text_color_sig_layer1 = '#495A7A'
edge_text_color_sig_layer2 = '#4A7A49'
edge_text_color_ns_layer1 = '#888888'
edge_text_color_ns_layer2 = '#888888'

for src, tgt, coef, sig in edges:
    x0, y0 = pos[src]
    x1, y1 = pos[tgt]

    # Determine edge color based on source node layer and significance
    current_lw = 1.5
    current_alpha = 0.8
    text_fontweight = 'normal'

    if src in ['A', 'B', 'C']:
        if sig == 'n.s.':
            current_color = ns_color_layer1
            text_color_val = edge_text_color_ns_layer1
            current_linestyle = '--'
        else:
            current_color = sig_color_layer1
            text_color_val = edge_text_color_sig_layer1
            current_lw = 2.2
            current_alpha = 1.0
            text_fontweight = 'bold'
            current_linestyle = '-'
    elif src in ['D', 'E', 'F']:
        if sig == 'n.s.':
            current_color = ns_color_layer2
            text_color_val = edge_text_color_ns_layer2
            current_linestyle = '--'
        else:
            current_color = sig_color_layer2
            text_color_val = edge_text_color_sig_layer2
            current_lw = 2.2
            current_alpha = 1.0
            text_fontweight = 'bold'
            current_linestyle = '-'
    else: # Edges from other nodes (e.g., Y to nowhere, though not in this graph) or unexpected sources
        current_color = '#A0A0A0' # Default grey
        text_color_val = '#808080'
        current_linestyle = '-'

    # Determine connection style for curved or straight arrows
    connectionstyle = "arc3,rad=0"
    if x0 == x1 or y0 == y1: # Straight line
        connectionstyle = "arc3,rad=0"
    elif (src == 'B' and tgt == 'A') or (src == 'A' and tgt == 'B'):
         connectionstyle = "arc3,rad=0.2" # Curve for B-A path
    elif (src == 'C' and tgt == 'B') or (src == 'B' and tgt == 'C'):
         connectionstyle = "arc3,rad=-0.2" # Curve for C-B path
    elif src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:# Input to Mental State
         connectionstyle = "arc3,rad=0.1" # Curve for these paths
    elif src in ['D', 'E', 'F'] and tgt == 'Y': # Mental State to Performance
         connectionstyle = "arc3,rad=0.1" # Curve for these paths
    else: # Default for other potential curves
        connectionstyle = "arc3,rad=0.1"

    ax.annotate('', xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle='-|>,head_width=0.5,head_length=1', connectionstyle=connectionstyle,
                                color=current_color, lw=current_lw, alpha=current_alpha,
                                linestyle=current_linestyle, # Use determined linestyle
                                shrinkA=38, shrinkB=38),
                zorder=2)

    # Place coefficient label at midpoint
    # Adjust label position based on connection style and source/target nodes
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    if connectionstyle != "arc3,rad=0":
        if src == 'B' and tgt == 'A': # B -> A (curved up)
            xm, ym = (x0 + x1) / 2 + 0.1, (y0 + y1) / 2 + 0.35
        elif src == 'C' and tgt == 'B': # C -> B (curved down)
            xm, ym = (x0 + x1) / 2 + 0.1, (y0 + y1) / 2 - 0.35
        elif src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:# Input to Mental State
             xm, ym = (x0 + x1) / 2 + 0.2, (y0 + y1) / 2 + 0.1 # Adjust position for these curves
        elif src in ['D', 'E', 'F'] and tgt == 'Y': # Mental State to Performance
             xm, ym = (x0 + x1) / 2 - 0.2, (y0 + y1) / 2 + 0.1 # Adjust position for these curves
        else: # Default for other potential curves
            xm, ym = (x0 + x1) / 2, (y0 + y1) / 2 + 0.25
    else: # Straight paths
         xm, ym = (x0 + x1) / 2, (y0 + y1) / 2 + 0.25

    label = f"{coef:+.2f} {sig}"
    ax.text(xm, ym, label, fontsize=24, color=text_color_val, ha='center', va='center', alpha=current_alpha, fontweight=text_fontweight,
            bbox=dict(boxstyle="round,pad=0.6", facecolor='white', alpha=0.8, edgecolor='gray'))

# Remove axis and set limits
ax.set_xlim(0, 5)
ax.set_ylim(-0.5, 4.2)
ax.axis('off')
plt.title('SEM Network: Effects of Rider Attributes and Mental States on Performance', fontsize=32, pad=20, fontweight='bold', color='#333333')
plt.tight_layout(pad=1.5)

output_filename = 'analysis_results/semplot_rider_performance_academic.png'
plt.savefig(output_filename, dpi=300, bbox_inches='tight')
plt.show()
print(f'Academic style SEM network graph saved to {output_filename}')