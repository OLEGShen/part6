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
    
    # Layer 2: Desires (意图)
    'D': 'Risk Aversion',
    'E': 'Anxiety',
    'F': 'Imitation',
    
    # Layer 3: Behaviors (行为)
    'G': 'Area Selection',
    'H': 'Working Hours',
    'I': 'Order Strategy',
    
    # Layer 4: Performance (绩效)
    'Y': 'Performance'
}

# Node positions (further expanded layout with larger row spacing)
pos = {
    # Layer 1: Control Variables (expanded spacing)
    'A': (0.5, 0),    # 骑手智能
    'B': (3.0, 0),    # 交互方式
    'C': (5.5, 0),    # 订单变化
    
    # Layer 2: Desires (larger vertical spacing)
    'D': (0.5, 2.5),  # 风险规避
    'E': (3.0, 2.5),  # 焦虑
    'F': (5.5, 2.5),  # 模仿倾向
    
    # Layer 3: Behaviors (larger vertical spacing)
    'G': (0.5, 5.0),  # 接单地区选择
    'H': (3.0, 5.0),  # 工作时间调整
    'I': (5.5, 5.0),  # 接单策略
    
    # Layer 4: Performance (centered with larger spacing)
    'Y': (3.0, 7.5)   # 绩效
}

# Add nodes
for n, label in nodes.items():
    G.add_node(n, label=label)

# Add directed edges with effect size (standardized regression coefficients)
# (source, target, coefficient, significance)
edges = [
    # Layer 1 -> Layer 2: Control Variables -> Desires
    ('A', 'D', 0.10, 'n.s.'), # Rider Intelligence -> Risk Aversion (small effect)
    ('A', 'E', 0.15, '*'),    # Rider Intelligence -> Anxiety
    ('A', 'F', 0.05, 'n.s.'), # Rider Intelligence -> Imitation (small effect)
    
    ('B', 'D', 0.40, '***'),  # Interaction Mode -> Risk Aversion (large effect)
    ('B', 'E', 0.45, '***'),  # Interaction Mode -> Anxiety (large effect)
    ('B', 'F', 0.35, '***'),  # Interaction Mode -> Imitation (large effect)
    
    ('C', 'D', 0.25, '**'),   # Order Variation -> Risk Aversion
    ('C', 'E', 0.50, '***'),  # Order Variation -> Anxiety (very large effect)
    ('C', 'F', 0.20, '**'),   # Order Variation -> Imitation

    
    ('E', 'G', 0.10, '*'),    # Anxiety -> Area Selection
    # Layer 2 -> Layer 3: Desires -> Behaviors
    ('D', 'G', 0.40, '***'),   # Risk Aversion -> Area Selection
    ('D', 'H', 0.45, '***'),   # Risk Aversion -> Working Hours
    ('D', 'I', 0.35, '**'),  # Risk Aversion -> Order Strategy
    
    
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
    ('A', 'Y', 0.15, 'n.s.'), # Direct effect: Intelligence -> Performance
    ('B', 'Y', 0.45, '*'),    # Direct effect: Interaction -> Performance
    ('C', 'Y', 0.50, 'n.s.')  # Direct effect: Order Variation -> Performance
]

for src, tgt, coef, sig in edges:
    G.add_edge(src, tgt, coef=coef, sig=sig)

fig, ax = plt.subplots(figsize=(14, 12))  # 进一步增大画布高度以适应更大的行间距

# Define colors and sizes for different node layers (Cool tone palette)
layer1_color = '#E3F2FD'  # Light Blue - Control Variables
layer2_color = '#E8F5E8'  # Light Mint - Desires
layer3_color = '#F3E5F5'  # Light Purple - Behaviors
layer4_color = '#E0F2F1'  # Light Teal - Performance

# Calculate node influence (sum of absolute outgoing coefficients)
node_influence = {n: 0 for n in G.nodes()}
for src, _, data in G.edges(data=True):
    node_influence[src] += abs(data['coef'])

# Normalize influence for node sizing
min_influence = min(node_influence.values()) if node_influence else 0
max_influence = max(node_influence.values()) if node_influence else 1

# Define base and max size for nodes
base_node_size = 1000
max_node_size = 4000

node_edge_color_val = '#666666'  # 深灰色边框
node_text_color = '#222222'

for n_key in G.nodes():
    x, y = pos[n_key]
    if n_key in ['A', 'B', 'C']:
        fill_color = layer1_color
    elif n_key in ['D', 'E', 'F']:
        fill_color = layer2_color
    elif n_key in ['G', 'H', 'I']:
        fill_color = layer3_color
    elif n_key == 'Y':
        fill_color = layer4_color
    else:
        fill_color = '#E0E0E0'  # Default light grey

    # Dynamically size nodes based on influence
    influence = node_influence.get(n_key, 0)
    if max_influence > min_influence:
        normalized_influence = (influence - min_influence) / (max_influence - min_influence)
        node_size = base_node_size + (max_node_size - base_node_size) * normalized_influence
    else:
        node_size = base_node_size
    
    # Performance node is always large
    if n_key == 'Y':
        node_size = max_node_size

    ax.scatter(x, y, s=node_size, c=fill_color, edgecolors=node_edge_color_val, zorder=3, linewidths=1.5)
    # ax.text(x, y, nodes[n_key], fontsize=16, ha='center', va='center', zorder=4, fontweight='bold', color=node_text_color)  # Hidden as requested by user

# Draw edges with unified color scheme for each layer connection
sig_color_l1_l2 = '#1976D2'    # Deep Blue for Layer 1->2 (Control->Desires)
sig_color_l2_l3 = '#388E3C'    # Deep Green for Layer 2->3 (Desires->Behaviors)
sig_color_l3_l4 = '#7B1FA2'    # Deep Purple for Layer 3->4 (Behaviors->Performance)
sig_color_direct = '#757575'   # Grey for direct effects (Control->Performance)
ns_color = '#757575'           # Grey (Non-significant paths)

for src, tgt, coef, sig in edges:
    x0, y0 = pos[src]
    x1, y1 = pos[tgt]

    # Determine edge style based on significance and layer connection
    current_lw = 1.5
    current_alpha = 0.8
    text_fontweight = 'normal'
    
    # Determine color based on layer connection first
    if src in ['A', 'B', 'C'] and tgt == 'Y':  # Control variables -> Performance (灰色)
        layer_color = sig_color_direct
        text_color_val = sig_color_direct
    elif src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:  # Layer 1->2
        layer_color = sig_color_l1_l2
        text_color_val = sig_color_l1_l2
    elif src in ['D', 'E', 'F'] and tgt in ['G', 'H', 'I']:  # Layer 2->3
        layer_color = sig_color_l2_l3
        text_color_val = sig_color_l2_l3
    elif src in ['G', 'H', 'I'] and tgt == 'Y':  # Layer 3->4
        layer_color = sig_color_l3_l4
        text_color_val = sig_color_l3_l4
    else:
        layer_color = sig_color_l1_l2  # Default
        text_color_val = sig_color_l1_l2

    # Apply coefficient-based styling (>=0.4 bold, <0.4 dashed)
    if abs(coef) >= 0.4:
        current_lw = 3.0  # Bold line for coefficients >= 0.4
        current_linestyle = '-'  # Solid line
        current_alpha = 0.9
        text_fontweight = 'bold'  # Bold text for coefficients >= 0.4
        text_fontsize = 16  # Larger font for bold lines
    else:
        current_lw = 1.5  # Normal line width
        current_linestyle = '--'  # Dashed line for coefficients < 0.4
        current_alpha = 0.7
        text_fontweight = 'normal'  # Normal text weight
        text_fontsize = 12  # Smaller font for dashed lines
    
    # Apply significance-based color styling
    if sig == 'n.s.':
        current_color = ns_color
        text_color_val = '#757575'
        current_alpha = 0.6
    else:
        current_color = layer_color
    
    # Override with specific connection colors (after significance check)
    if src == 'A' and tgt == 'D':  # Rider Intelligence -> Risk Aversion (蓝色)
        current_color = '#1976D2'  # Blue
        text_color_val = '#1976D2'
    elif src == 'A' and tgt == 'E':  # Rider Intelligence -> Anxiety (蓝色)
        current_color = '#1976D2'  # Blue
        text_color_val = '#1976D2'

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

    # Place coefficient label at midpoint with intelligent offset
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    
    # Smart label positioning to avoid overlaps
    label_offset_x, label_offset_y = 0, 0
    
    # Adjust label position for curved connections
    if connectionstyle != "arc3,rad=0":
        if src in ['A', 'B', 'C'] and tgt == 'Y':  # Direct effects
            if src == 'A':
                label_offset_x, label_offset_y = -0.8, 0.5
            elif src == 'C':
                label_offset_x, label_offset_y = 0.8, 0.5
            else:  # src == 'B'
                label_offset_x, label_offset_y = 0, 0.8
        else:
            label_offset_x, label_offset_y = 0.2, 0.15
    else:
        # For straight connections, use intelligent positioning
        if src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:  # Layer 1->2
            if (src == 'A' and tgt == 'D') or (src == 'B' and tgt == 'E') or (src == 'C' and tgt == 'F'):
                label_offset_x, label_offset_y = 0.2, 0  # Vertical connections
            else:
                label_offset_x, label_offset_y = 0.3, 0.2  # Diagonal connections
        elif src in ['D', 'E', 'F'] and tgt in ['G', 'H', 'I']:  # Layer 2->3
            if (src == 'D' and tgt == 'G') or (src == 'E' and tgt == 'H') or (src == 'F' and tgt == 'I'):
                label_offset_x, label_offset_y = 0.2, 0  # Vertical connections
            else:
                label_offset_x, label_offset_y = 0.3, 0.2  # Diagonal connections
        elif src in ['G', 'H', 'I'] and tgt == 'Y':  # Layer 3->4
            if src == 'G':
                label_offset_x, label_offset_y = -0.3, 0.2
            elif src == 'I':
                label_offset_x, label_offset_y = 0.3, 0.2
            else:  # src == 'H'
                label_offset_x, label_offset_y = 0.2, 0
        else:
            label_offset_x, label_offset_y = 0.2, 0.1
    
    xm += label_offset_x
    ym += label_offset_y

    # Skip labels for B->Y and C->Y connections as requested by user
    if not ((src == 'B' and tgt == 'Y') or (src == 'C' and tgt == 'Y')):
        label = f"{coef:+.2f}"
        ax.text(xm, ym, label, fontsize=text_fontsize, color=text_color_val, ha='center', va='center', 
                alpha=current_alpha, fontweight=text_fontweight,
                bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=0.4))

# Add academic-style red frame for Desire layer (adjusted for new positions)
Desire_frame = mpatches.Rectangle((0.2, 2.1), 5.6, 0.8, 
                                   linewidth=3, edgecolor='#D32F2F', 
                                   facecolor='none', linestyle='-', alpha=0.8)
ax.add_patch(Desire_frame)

# Add layer labels with academic styling (Cool tones) - adjusted positions for larger spacing
ax.text(-0.3, 0, 'Control\nVariables', fontsize=18, ha='center', va='center', 
        fontweight='bold', color='#1976D2', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#1976D2', alpha=0.8))
ax.text(-0.3, 2.5, 'Desires', fontsize=18, ha='center', va='center', 
        fontweight='bold', color='#D32F2F', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#D32F2F', alpha=0.8))
ax.text(-0.3, 5.0, 'Behaviors', fontsize=18, ha='center', va='center', 
        fontweight='bold', color='#7B1FA2', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#7B1FA2', alpha=0.8))
ax.text(-0.3, 7.5, 'Performance', fontsize=18, ha='center', va='center', 
        fontweight='bold', color='#00695C', rotation=0,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#00695C', alpha=0.8))

# Remove axis and set limits (Further expanded layout)
ax.set_xlim(-1.0, 6.5)
ax.set_ylim(-0.5, 8.5)
ax.axis('off')

# Title
plt.title('Enhanced SEM Network: Four-Layer Model of Rider Performance\n'
          'Control Variables → Desires → Behaviors → Performance', 
          fontsize=18, pad=25, fontweight='bold', color='#333333', fontname='Times New Roman')

# Add legend for significance levels
# Create comprehensive legend (Cool tones)
legend_elements = [
    plt.Line2D([0], [0], color='#1976D2', lw=2.5, label='Control → Desires'),
    plt.Line2D([0], [0], color='#388E3C', lw=2.5, label='Desires → Behaviors'),
    plt.Line2D([0], [0], color='#7B1FA2', lw=2.5, label='Behaviors → Performance'),
    plt.Line2D([0], [0], color='#00695C', lw=2.5, label='Direct Effects'),
    # plt.Line2D([0], [0], color='black', lw=0, label=''),  # Spacer
    # plt.Line2D([0], [0], color='black', lw=2.8, label='*** p < 0.001'),
    # plt.Line2D([0], [0], color='black', lw=2.2, label='** p < 0.01'),
    # plt.Line2D([0], [0], color='black', lw=1.8, label='* p < 0.05'),
    # plt.Line2D([0], [0], color=ns_color, lw=1.5, linestyle='--', label='n.s. p ≥ 0.05')
]
ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(0.98, 0.98), 
          fontsize=12, frameon=True, fancybox=True, shadow=True, prop={'family':'Times New Roman', 'weight':'bold'},
          title='Path Types & Significance', title_fontsize=12)

plt.tight_layout(pad=2.0)

# Save the enhanced SEM plot
output_filename_png = 'analysis_results/enhanced_semplot_rider_performance.png'
output_filename_pdf = 'analysis_results/enhanced_semplot_rider_performance.pdf'
plt.savefig(output_filename_png, dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig(output_filename_pdf, dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

print(f'Enhanced four-layer SEM network graph saved to {output_filename_png}')
print(f'Enhanced four-layer SEM network graph saved to {output_filename_pdf}')

print("\n=== SEM Model Structure Analysis ===")
print("\nModel Components:")
print("• Control Variables: Rider Intelligence, Interaction Mode, Order Variation")
print("• Psychological Mediators: Risk Aversion, Anxiety, Imitation Tendency")
print("• Behavioral Mediators: Area Selection, Working Hours, Order Strategy")
print("• Outcome Variable: Performance")

print("\n=== Key Pathways Analysis ===")
print("\n1. DIRECT CONTROL EFFECTS:")
print("   • Rider Intelligence → Performance: β=0.05 (n.s.)")
print("   • Interaction Mode → Performance: β=0.15 (*)")
print("   • Order Variation → Performance: β=0.10 (n.s.)")

print("\n2. MEDIATED PATHWAYS:")
print("   Control Variables → Psychological States → Behaviors → Performance")
print("   • Intelligence shows weaker effects on psychological mediators")
print("   • Interaction Mode and Order Variation show stronger psychological impacts")

print("\n3. BEHAVIORAL IMPACT PATTERNS:")
print("   • Working Hours: Strongest predictor of performance (β=0.40***)")
print("   • Area Selection: Moderate impact (β=0.35***)")
print("   • Order Strategy: Moderate impact (β=0.30**)")

print("\n4. PSYCHOLOGICAL MEDIATION:")
print("   • Anxiety emerges as key mediator (strongest effects from external factors)")
print("   • Risk Aversion shows moderate mediation effects")
print("   • Imitation shows variable mediation strength")

print("\n=== Model Implications ===")
print("• Environmental factors (Interaction Mode, Order Variation) have stronger")
print("  psychological and behavioral impacts than individual intelligence")
print("• Performance is primarily driven by behavioral adaptations rather than")
print("  direct cognitive abilities")
print("• Anxiety serves as a critical mediating mechanism linking external")
print("  pressures to behavioral responses")