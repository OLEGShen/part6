import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 14  # 基础字体大小

# 创建有向图
G = nx.DiGraph()

# 节点定义（中文）- 四层结构
nodes = {
    # 第一层：控制变量
    'A': '骑手智能',
    'B': '交互方式',
    'C': '订单量',

    # 第二层：意图
    'D': '风险规避',
    'E': '焦虑',
    'F': '模仿倾向',

    # 第三层：行为
    'G': '区域选择',
    'H': '工作时长',
    'I': '接单策略',

    # 第四层：绩效
    'Y': '内卷程度'
}

# 节点位置（扩大间距，避免重叠）
pos = {
    # 第一层：控制变量（增大间距）
    'A': (0.5, 0),    # 骑手智能
    'B': (2.5, 0),    # 交互方式
    'C': (4.5, 0),    # 订单变化
    
    # 第二层：意图（增大间距）
    'D': (0.5, 2.0),  # 风险规避
    'E': (2.5, 2.0),  # 焦虑
    'F': (4.5, 2.0),  # 模仿倾向
    
    # 第三层：行为（增大间距）
    'G': (0.5, 4.0),  # 接单地区选择
    'H': (2.5, 4.0),  # 工作时间调整
    'I': (4.5, 4.0),  # 接单策略
    
    # 第四层：绩效（居中）
    'Y': (2.5, 6.0)   # 绩效
}

# 添加节点
for n, label in nodes.items():
    G.add_node(n, label=label)

# 添加有向边及效应大小（标准化回归系数）
# (源节点, 目标节点, 系数, 显著性)
edges = [
    # 第一层 -> 第四层 (直接效应)
    ('A', 'Y', 0.08, 'n.s.'),  # 骑手智能 -> 内卷程度 (相关性低)
    ('B', 'Y', 0.65, '***'),   # 交互方式 -> 内卷程度 (相关性高)
    ('C', 'Y', 0.72, '***'),   # 订单量 -> 内卷程度 (相关性高)

    # 意图 -> 行为
    ('D', 'G', 0.40, '**'),   # 风险规避 -> 区域选择
    ('D', 'H', 0.45, '**'),   # 风险规避 -> 工作时长
    ('D', 'I', 0.35, '***'),  # 风险规避 -> 接单策略

    ('E', 'G', 0.20, '*'),    # 焦虑 -> 区域选择
    ('E', 'H', 0.40, '***'),  # 焦虑 -> 工作时长
    ('E', 'I', 0.15, '*'),    # 焦虑 -> 接单策略

    ('F', 'G', 0.25, '**'),   # 模仿 -> 区域选择
    ('F', 'H', 0.20, '*'),    # 模仿 -> 工作时长
    ('F', 'I', 0.30, '**'),   # 模仿 -> 接单策略

    # 控制变量 -> 意图
    ('A', 'D', 0.25, '**'),
    ('A', 'E', 0.15, '*'),
    ('A', 'F', 0.10, 'n.s.'),
    ('B', 'D', 0.35, '***'),
    ('B', 'E', 0.40, '***'),
    ('B', 'F', 0.30, '**'),
    ('C', 'D', 0.20, '*'),
    ('C', 'E', 0.45, '***'),
    ('C', 'F', 0.15, '*'),

    # 行为 -> 绩效
    ('G', 'Y', 0.35, '***'),
    ('H', 'Y', 0.40, '***'),
    ('I', 'Y', 0.30, '**')
]

for src, tgt, coef, sig in edges:
    G.add_edge(src, tgt, coef=coef, sig=sig)

fig, ax = plt.subplots(figsize=(14, 10))  # 增大画布以适应优化布局

# 为不同节点层定义颜色和大小（冷色调调色板）
layer1_color = '#E3F2FD'  # 浅蓝色 - 控制变量
layer2_color = '#E8F5E8'  # 浅薄荷色 - 意图
layer3_color = '#F3E5F5'  # 浅紫色 - 行为
layer4_color = '#E0F2F1'  # 浅青色 - 绩效

# 计算节点影响力（所有出向路径系数绝对值之和）
node_influence = {n: 0 for n in G.nodes()}
for src, _, data in G.edges(data=True):
    node_influence[src] += abs(data['coef'])

# 归一化影响力以便调整节点大小
min_influence = min(node_influence.values()) if node_influence else 0
max_influence = max(node_influence.values()) if node_influence else 1

# 定义节点的基础和最大尺寸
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
        fill_color = '#E0E0E0'  # 默认浅灰色

    # 根据影响力动态调整节点大小
    influence = node_influence.get(n_key, 0)
    if max_influence > min_influence:
        normalized_influence = (influence - min_influence) / (max_influence - min_influence)
        node_size = base_node_size + (max_node_size - base_node_size) * normalized_influence
    else:
        node_size = base_node_size
    
    # 绩效节点始终较大
    if n_key == 'Y':
        node_size = max_node_size

    ax.scatter(x, y, s=node_size, c=fill_color, edgecolors=node_edge_color_val, zorder=3, linewidths=1.5)
    if nodes[n_key]:
        ax.text(x, y, nodes[n_key], fontsize=14, ha='center', va='center', zorder=4, fontweight='bold', color=node_text_color)

# 绘制边及效应大小标签 - 冷色调配色方案
sig_color_l1_l2 = '#1976D2'    # 深蓝色用于第一层->第二层
sig_color_l2_l3 = '#388E3C'    # 深绿色用于第二层->第三层  
sig_color_l3_l4 = '#7B1FA2'    # 深紫色用于第三层->第四层
sig_color_direct = '#00695C'   # 深青色用于直接效应
ns_color = '#757575'           # 灰色（非显著路径）

for src, tgt, coef, sig in edges:
    x0, y0 = pos[src]
    x1, y1 = pos[tgt]

    # 根据显著性和层连接确定边样式
    current_lw = 1.5
    current_alpha = 0.8
    text_fontweight = 'normal'
    
    # 确定颜色基于层连接
    if src in ['A', 'B', 'C'] and tgt in ['D', 'E', 'F']:
        edge_color = sig_color_l1_l2
    elif src in ['D', 'E', 'F'] and tgt in ['G', 'H', 'I']:
        edge_color = sig_color_l2_l3
    elif src in ['G', 'H', 'I'] and tgt == 'Y':
        edge_color = sig_color_l3_l4
    elif src in ['A', 'B', 'C'] and tgt == 'Y':
        edge_color = sig_color_direct
    else:
        edge_color = '#666666'
    
    # 根据显著性调整线宽和透明度
    if sig == '***':
        current_lw = 2.8
        current_alpha = 0.9
        text_fontweight = 'bold'
        text_color_val = edge_color
    elif sig == '**':
        current_lw = 2.2
        current_alpha = 0.8
        text_fontweight = 'bold'
        text_color_val = edge_color
    elif sig == '*':
        current_lw = 1.8
        current_alpha = 0.7
        text_fontweight = 'normal'
        text_color_val = edge_color
    else:  # n.s.
        current_lw = 1.5
        current_alpha = 0.5
        text_fontweight = 'normal'
        edge_color = ns_color
        text_color_val = ns_color
    
    # 绘制边
    if sig == 'n.s.':
        ax.plot([x0, x1], [y0, y1], color=edge_color, linewidth=current_lw, alpha=current_alpha, linestyle='--', zorder=1)
    else:
        ax.plot([x0, x1], [y0, y1], color=edge_color, linewidth=current_lw, alpha=current_alpha, zorder=1)
    
    # 添加箭头
    dx = x1 - x0
    dy = y1 - y0
    length = (dx**2 + dy**2)**0.5
    if length > 0:
        dx_norm = dx / length
        dy_norm = dy / length
        
        # 箭头位置（在目标节点边缘）
        arrow_offset = 0.25
        arrow_x = x1 - dx_norm * arrow_offset
        arrow_y = y1 - dy_norm * arrow_offset
        
        ax.annotate('', xy=(x1, y1), xytext=(arrow_x, arrow_y),
                   arrowprops=dict(arrowstyle='->', color=edge_color, lw=current_lw*0.8, alpha=current_alpha))
    
    # 添加效应大小标签（智能偏移避免重叠）
    xm = (x0 + x1) / 2
    ym = (y0 + y1) / 2
    
    # 根据边的方向和位置计算标签偏移
    dx = x1 - x0
    dy = y1 - y0
    
    # 计算垂直于边的偏移方向
    if abs(dx) > abs(dy):  # 主要是水平边
        offset_x = 0
        offset_y = 0.15 if dy >= 0 else -0.15
    else:  # 主要是垂直边
        offset_x = 0.2 if dx >= 0 else -0.2
        offset_y = 0
    
    # 特殊处理重叠严重的区域
    edge_key = f"{src}-{tgt}"
    special_offsets = {
        'A-D': (-0.15, 0.1),
        'A-E': (-0.1, -0.15),
        'A-F': (0.1, -0.1),
        'B-D': (0, 0.2),
        'B-E': (0, 0),
        'B-F': (0, -0.2),
        'C-D': (0.15, 0.1),
        'C-E': (0.1, -0.15),
        'C-F': (-0.1, -0.1),
        'D-G': (-0.2, 0),
        'D-H': (-0.1, 0.15),
        'D-I': (0.1, 0.15),
        'E-G': (-0.15, -0.1),
        'E-H': (0, 0),
        'E-I': (0.15, -0.1),
        'F-G': (-0.1, -0.15),
        'F-H': (0.1, -0.15),
        'F-I': (0.2, 0),
        'G-Y': (-0.3, 0.1),
        'H-Y': (0, 0.2),
        'I-Y': (0.3, 0.1),
        'B-Y': (-0.2, 0),
        'C-Y': (0.2, 0),
        'A-Y': (0, -0.3)
    }
    
    if edge_key in special_offsets:
        offset_x, offset_y = special_offsets[edge_key]
    
    label_x = xm + offset_x
    label_y = ym + offset_y
    
    label = f"{coef:+.2f} {sig}"
    ax.text(label_x, label_y, label, fontsize=11, color=text_color_val, ha='center', va='center', 
            alpha=current_alpha, fontweight='bold',
            bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=0.2))

# 为意图层添加学术风格的红色边框（调整位置）
Desire_frame = mpatches.Rectangle((0.2, 1.6), 4.6, 0.8, 
                                   linewidth=3, edgecolor='#D32F2F', 
                                   facecolor='none', linestyle='-', alpha=0.8)
ax.add_patch(Desire_frame)

# 添加层标签（学术风格，冷色调）
# ax.text(0.2, 0, '控制\n变量', fontsize=18, ha='center', va='center', 
#         fontweight='bold', color='#1976D2', rotation=0,
#         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#1976D2', alpha=0.8))
# ax.text(0.2, 1.5, '意图', fontsize=18, ha='center', va='center', 
#         fontweight='bold', color='#D32F2F', rotation=0,
#         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#D32F2F', alpha=0.8))
# ax.text(0.2, 3.0, '行为', fontsize=18, ha='center', va='center', 
#         fontweight='bold', color='#7B1FA2', rotation=0,
#         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#7B1FA2', alpha=0.8))
# ax.text(0.2, 4.5, '绩效', fontsize=18, ha='center', va='center', 
#         fontweight='bold', color='#00695C', rotation=0,
#         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#00695C', alpha=0.8))

# 移除坐标轴并设置限制（扩大布局）
ax.set_xlim(-0.5, 5.5)
ax.set_ylim(-0.5, 7.0)
ax.axis('off')

# 标题
# plt.title('增强型SEM网络：骑手绩效四层模型\n'
#           '控制变量 → 意图 → 行为 → 绩效', 
#           fontsize=18, pad=25, fontweight='bold', color='#333333')

# 添加显著性水平图例
# 创建综合图例（冷色调）
# legend_elements = [
#     plt.Line2D([0], [0], color='#1976D2', lw=2.5, label=''),
#     plt.Line2D([0], [0], color='#388E3C', lw=2.5, label=''),
#     plt.Line2D([0], [0], color='#7B1FA2', lw=2.5, label=''),
#     plt.Line2D([0], [0], color='#757575', lw=2.5, label=''),
# ]
# ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(0.98, 0.98), 
#           fontsize=12, frameon=True, fancybox=True, shadow=True, prop={'weight':'bold'},
#           title='', title_fontsize=12)

plt.tight_layout(pad=2.0)

# 保存增强型SEM图
output_filename_png = 'analysis_results/enhanced_semplot_rider_performance_chinese.png'
output_filename_pdf = 'analysis_results/enhanced_semplot_rider_performance_chinese.pdf'
plt.savefig(output_filename_png, dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig(output_filename_pdf, dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

# print(f'增强型四层SEM网络图已保存至 {output_filename_png}')
# print(f'增强型四层SEM网络图已保存至 {output_filename_pdf}')
# print('\n模型结构：')
# print('第一层（控制）：骑手智能、交互方式、订单变化')
# print('第二层（意图）：风险规避、焦虑、模仿倾向')
# print('第三层（行为）：区域选择、工作时间、接单策略')
# print('第四层（绩效）：整体绩效')
# print('\n关键路径：')
# print('- 交互方式与订单变化 → 风险规避与焦虑 → 行为改变 → 绩效')
# print('- 控制变量对绩效的直接效应很小')
print('- 通过意图和行为的中介作用解释了大部分方差')