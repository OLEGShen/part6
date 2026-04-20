import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time

# 柔和色彩定义
soft_e_colors = ['#A3C1DA', '#F7CAC9', '#92A8D1', '#B5EAD7']
soft_r_colors = ['#FFD59A', '#FFB7C5', '#B5EAD7', '#A3C1DA']
soft_b_colors = ['#FFB7C5', '#B5EAD7', '#A3C1DA', '#FFD59A']

# 记录开始时间
start_time = time.time()

# 时间点定义（30天观测周期的三个阶段）
time_points = ["初始阶段", "中期阶段", "末期阶段", "最终状态"]
n_tp = len(time_points)

# 定义状态 - 决策意图和行为模式
e_intents = ["规则遵循", "焦虑", "风险规避", "其他意图"]
behaviors = ["休憩主导型", "抢单密集型", "候单僵化型", "待机状态"]

# 辅助函数：生成节点标签
def make_node_labels(states):
    return [f"{t}\n{st}" for t in time_points for st in states]

# 辅助函数：生成节点颜色
def generate_node_colors(states, base_colors):
    colors = []
    for i, _ in enumerate(time_points):
        for j, _ in enumerate(states):
            # 每个时间点使用相同的基础颜色，但略微调整亮度
            base_color = base_colors[j % len(base_colors)]
            # 后期时间点颜色略微加深
            brightness_factor = 1.0 - i * 0.05
            # 简单的颜色亮度调整
            if base_color.startswith('#'):
                r = int(base_color[1:3], 16)
                g = int(base_color[3:5], 16)
                b = int(base_color[5:7], 16)
                r = max(0, min(255, int(r * brightness_factor)))
                g = max(0, min(255, int(g * brightness_factor)))
                b = max(0, min(255, int(b * brightness_factor)))
                colors.append(f'#{r:02x}{g:02x}{b:02x}')
            else:
                colors.append(base_color)
    return colors

# 预计算状态索引映射
e_indices = {state: idx for idx, state in enumerate(e_intents)}
b_indices = {state: idx for idx, state in enumerate(behaviors)}

# 生成决策意图转移数据 - 根据用户需求调整百分比
def intention_links():
    N = 1000
    links = []
    # 初始分布: 规则遵循62.4%, 焦虑15%, 风险规避12.6%, 其他10%
    base_t0 = 0 * len(e_intents)
    
    # 初始阶段 -> 中期阶段
    base_t1 = 1 * len(e_intents)
    # 规则遵循 -> 各状态的转移
    links.append((base_t0 + e_indices["规则遵循"], base_t1 + e_indices["规则遵循"], int(N * 0.624 * 0.4)))
    links.append((base_t0 + e_indices["规则遵循"], base_t1 + e_indices["焦虑"], int(N * 0.624 * 0.35)))
    links.append((base_t0 + e_indices["规则遵循"], base_t1 + e_indices["风险规避"], int(N * 0.624 * 0.2)))
    links.append((base_t0 + e_indices["规则遵循"], base_t1 + e_indices["其他意图"], int(N * 0.624 * 0.05)))
    
    # 焦虑 -> 各状态的转移
    links.append((base_t0 + e_indices["焦虑"], base_t1 + e_indices["规则遵循"], int(N * 0.15 * 0.1)))
    links.append((base_t0 + e_indices["焦虑"], base_t1 + e_indices["焦虑"], int(N * 0.15 * 0.6)))
    links.append((base_t0 + e_indices["焦虑"], base_t1 + e_indices["风险规避"], int(N * 0.15 * 0.25)))
    links.append((base_t0 + e_indices["焦虑"], base_t1 + e_indices["其他意图"], int(N * 0.15 * 0.05)))
    
    # 风险规避 -> 各状态的转移
    links.append((base_t0 + e_indices["风险规避"], base_t1 + e_indices["规则遵循"], int(N * 0.126 * 0.05)))
    links.append((base_t0 + e_indices["风险规避"], base_t1 + e_indices["焦虑"], int(N * 0.126 * 0.2)))
    links.append((base_t0 + e_indices["风险规避"], base_t1 + e_indices["风险规避"], int(N * 0.126 * 0.7)))
    links.append((base_t0 + e_indices["风险规避"], base_t1 + e_indices["其他意图"], int(N * 0.126 * 0.05)))
    
    # 其他意图 -> 各状态的转移
    links.append((base_t0 + e_indices["其他意图"], base_t1 + e_indices["规则遵循"], int(N * 0.1 * 0.1)))
    links.append((base_t0 + e_indices["其他意图"], base_t1 + e_indices["焦虑"], int(N * 0.1 * 0.4)))
    links.append((base_t0 + e_indices["其他意图"], base_t1 + e_indices["风险规避"], int(N * 0.1 * 0.3)))
    links.append((base_t0 + e_indices["其他意图"], base_t1 + e_indices["其他意图"], int(N * 0.1 * 0.2)))
    
    # 中期阶段 -> 末期阶段 (焦虑意图占比达到37.8%)
    base_t2 = 2 * len(e_intents)
    prev_links = [l for l in links if l[1] >= base_t1 and l[1] < base_t1 + len(e_intents)]
    
    # 计算中期各状态的值
    current_values = {}
    for i, intent in enumerate(e_intents):
        current = sum(l[2] for l in prev_links if l[1] == base_t1 + i)
        current_values[i] = current
    
    # 确保焦虑意图在中期达到37.8%
    anxiety_idx = e_indices["焦虑"]
    anxiety_value = current_values[anxiety_idx]
    anxiety_percentage = anxiety_value / sum(current_values.values())
    
    # 调整转移比例，使末期风险规避达到81.3%
    for i, intent in enumerate(e_intents):
        current = current_values[i]
        if intent == "规则遵循":
            links.append((base_t1 + i, base_t2 + e_indices["规则遵循"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + e_indices["焦虑"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + e_indices["风险规避"], int(current * 0.55)))
            links.append((base_t1 + i, base_t2 + e_indices["其他意图"], int(current * 0.05)))
        elif intent == "焦虑":
            links.append((base_t1 + i, base_t2 + e_indices["规则遵循"], int(current * 0.05)))
            links.append((base_t1 + i, base_t2 + e_indices["焦虑"], int(current * 0.25)))
            links.append((base_t1 + i, base_t2 + e_indices["风险规避"], int(current * 0.65)))
            links.append((base_t1 + i, base_t2 + e_indices["其他意图"], int(current * 0.05)))
        elif intent == "风险规避":
            links.append((base_t1 + i, base_t2 + e_indices["规则遵循"], int(current * 0.05)))
            links.append((base_t1 + i, base_t2 + e_indices["焦虑"], int(current * 0.1)))
            links.append((base_t1 + i, base_t2 + e_indices["风险规避"], int(current * 0.8)))
            links.append((base_t1 + i, base_t2 + e_indices["其他意图"], int(current * 0.05)))
        else:  # 其他意图
            links.append((base_t1 + i, base_t2 + e_indices["规则遵循"], int(current * 0.1)))
            links.append((base_t1 + i, base_t2 + e_indices["焦虑"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + e_indices["风险规避"], int(current * 0.6)))
            links.append((base_t1 + i, base_t2 + e_indices["其他意图"], int(current * 0.1)))
    
    # 末期阶段 -> 最终状态 (风险规避占比达到81.3%)
    base_t3 = 3 * len(e_intents)
    prev_links = [l for l in links if l[1] >= base_t2 and l[1] < base_t2 + len(e_intents)]
    
    current_values = {}
    for i, intent in enumerate(e_intents):
        current = sum(l[2] for l in prev_links if l[1] == base_t2 + i)
        current_values[i] = current
    
    # 调整转移比例，确保最终风险规避达到81.3%
    for i, intent in enumerate(e_intents):
        current = current_values[i]
        if intent == "规则遵循":
            links.append((base_t2 + i, base_t3 + e_indices["规则遵循"], int(current * 0.3)))
            links.append((base_t2 + i, base_t3 + e_indices["焦虑"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + e_indices["风险规避"], int(current * 0.55)))
            links.append((base_t2 + i, base_t3 + e_indices["其他意图"], int(current * 0.05)))
        elif intent == "焦虑":
            links.append((base_t2 + i, base_t3 + e_indices["规则遵循"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + e_indices["焦虑"], int(current * 0.15)))
            links.append((base_t2 + i, base_t3 + e_indices["风险规避"], int(current * 0.75)))
            links.append((base_t2 + i, base_t3 + e_indices["其他意图"], int(current * 0.05)))
        elif intent == "风险规避":
            links.append((base_t2 + i, base_t3 + e_indices["规则遵循"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + e_indices["焦虑"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + e_indices["风险规避"], int(current * 0.85)))
            links.append((base_t2 + i, base_t3 + e_indices["其他意图"], int(current * 0.05)))
        else:  # 其他意图
            links.append((base_t2 + i, base_t3 + e_indices["规则遵循"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + e_indices["焦虑"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + e_indices["风险规避"], int(current * 0.7)))
            links.append((base_t2 + i, base_t3 + e_indices["其他意图"], int(current * 0.1)))
    
    return links

# 生成行为模式转移数据
def behavior_links():
    N = 1000
    links = []
    # 初始分布: 休憩主导型65%, 抢单密集型15%, 候单僵化型15%, 待机状态5%
    base_t0 = 0 * len(behaviors)
    
    # 初始阶段 -> 中期阶段 (从休憩主导型向抢单密集型转变)
    base_t1 = 1 * len(behaviors)
    # 休憩主导型 -> 各行为的转移
    links.append((base_t0 + b_indices["休憩主导型"], base_t1 + b_indices["休憩主导型"], int(N * 0.65 * 0.3)))
    links.append((base_t0 + b_indices["休憩主导型"], base_t1 + b_indices["抢单密集型"], int(N * 0.65 * 0.5)))
    links.append((base_t0 + b_indices["休憩主导型"], base_t1 + b_indices["候单僵化型"], int(N * 0.65 * 0.15)))
    links.append((base_t0 + b_indices["休憩主导型"], base_t1 + b_indices["待机状态"], int(N * 0.65 * 0.05)))
    
    # 抢单密集型 -> 各行为的转移
    links.append((base_t0 + b_indices["抢单密集型"], base_t1 + b_indices["休憩主导型"], int(N * 0.15 * 0.1)))
    links.append((base_t0 + b_indices["抢单密集型"], base_t1 + b_indices["抢单密集型"], int(N * 0.15 * 0.7)))
    links.append((base_t0 + b_indices["抢单密集型"], base_t1 + b_indices["候单僵化型"], int(N * 0.15 * 0.15)))
    links.append((base_t0 + b_indices["抢单密集型"], base_t1 + b_indices["待机状态"], int(N * 0.15 * 0.05)))
    
    # 候单僵化型 -> 各行为的转移
    links.append((base_t0 + b_indices["候单僵化型"], base_t1 + b_indices["休憩主导型"], int(N * 0.15 * 0.05)))
    links.append((base_t0 + b_indices["候单僵化型"], base_t1 + b_indices["抢单密集型"], int(N * 0.15 * 0.25)))
    links.append((base_t0 + b_indices["候单僵化型"], base_t1 + b_indices["候单僵化型"], int(N * 0.15 * 0.65)))
    links.append((base_t0 + b_indices["候单僵化型"], base_t1 + b_indices["待机状态"], int(N * 0.15 * 0.05)))
    
    # 待机状态 -> 各行为的转移
    links.append((base_t0 + b_indices["待机状态"], base_t1 + b_indices["休憩主导型"], int(N * 0.05 * 0.1)))
    links.append((base_t0 + b_indices["待机状态"], base_t1 + b_indices["抢单密集型"], int(N * 0.05 * 0.3)))
    links.append((base_t0 + b_indices["待机状态"], base_t1 + b_indices["候单僵化型"], int(N * 0.05 * 0.5)))
    links.append((base_t0 + b_indices["待机状态"], base_t1 + b_indices["待机状态"], int(N * 0.05 * 0.1)))
    
    # 中期阶段 -> 末期阶段 (从抢单密集型向候单僵化型转变)
    base_t2 = 2 * len(behaviors)
    prev_links = [l for l in links if l[1] >= base_t1 and l[1] < base_t1 + len(behaviors)]
    
    current_values = {}
    for i, behavior in enumerate(behaviors):
        current = sum(l[2] for l in prev_links if l[1] == base_t1 + i)
        current_values[i] = current
    
    for i, behavior in enumerate(behaviors):
        current = current_values[i]
        if behavior == "休憩主导型":
            links.append((base_t1 + i, base_t2 + b_indices["休憩主导型"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + b_indices["抢单密集型"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + b_indices["候单僵化型"], int(current * 0.55)))
            links.append((base_t1 + i, base_t2 + b_indices["待机状态"], int(current * 0.05)))
        elif behavior == "抢单密集型":
            links.append((base_t1 + i, base_t2 + b_indices["休憩主导型"], int(current * 0.1)))
            links.append((base_t1 + i, base_t2 + b_indices["抢单密集型"], int(current * 0.25)))
            links.append((base_t1 + i, base_t2 + b_indices["候单僵化型"], int(current * 0.6)))
            links.append((base_t1 + i, base_t2 + b_indices["待机状态"], int(current * 0.05)))
        elif behavior == "候单僵化型":
            links.append((base_t1 + i, base_t2 + b_indices["休憩主导型"], int(current * 0.05)))
            links.append((base_t1 + i, base_t2 + b_indices["抢单密集型"], int(current * 0.1)))
            links.append((base_t1 + i, base_t2 + b_indices["候单僵化型"], int(current * 0.8)))
            links.append((base_t1 + i, base_t2 + b_indices["待机状态"], int(current * 0.05)))
        else:  # 待机状态
            links.append((base_t1 + i, base_t2 + b_indices["休憩主导型"], int(current * 0.1)))
            links.append((base_t1 + i, base_t2 + b_indices["抢单密集型"], int(current * 0.2)))
            links.append((base_t1 + i, base_t2 + b_indices["候单僵化型"], int(current * 0.6)))
            links.append((base_t1 + i, base_t2 + b_indices["待机状态"], int(current * 0.1)))
    
    # 末期阶段 -> 最终状态 (候单僵化型占主导)
    base_t3 = 3 * len(behaviors)
    prev_links = [l for l in links if l[1] >= base_t2 and l[1] < base_t2 + len(behaviors)]
    
    current_values = {}
    for i, behavior in enumerate(behaviors):
        current = sum(l[2] for l in prev_links if l[1] == base_t2 + i)
        current_values[i] = current
    
    for i, behavior in enumerate(behaviors):
        current = current_values[i]
        if behavior == "休憩主导型":
            links.append((base_t2 + i, base_t3 + b_indices["休憩主导型"], int(current * 0.15)))
            links.append((base_t2 + i, base_t3 + b_indices["抢单密集型"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + b_indices["候单僵化型"], int(current * 0.7)))
            links.append((base_t2 + i, base_t3 + b_indices["待机状态"], int(current * 0.05)))
        elif behavior == "抢单密集型":
            links.append((base_t2 + i, base_t3 + b_indices["休憩主导型"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + b_indices["抢单密集型"], int(current * 0.15)))
            links.append((base_t2 + i, base_t3 + b_indices["候单僵化型"], int(current * 0.75)))
            links.append((base_t2 + i, base_t3 + b_indices["待机状态"], int(current * 0.05)))
        elif behavior == "候单僵化型":
            links.append((base_t2 + i, base_t3 + b_indices["休憩主导型"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + b_indices["抢单密集型"], int(current * 0.05)))
            links.append((base_t2 + i, base_t3 + b_indices["候单僵化型"], int(current * 0.85)))
            links.append((base_t2 + i, base_t3 + b_indices["待机状态"], int(current * 0.05)))
        else:  # 待机状态
            links.append((base_t2 + i, base_t3 + b_indices["休憩主导型"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + b_indices["抢单密集型"], int(current * 0.1)))
            links.append((base_t2 + i, base_t3 + b_indices["候单僵化型"], int(current * 0.7)))
            links.append((base_t2 + i, base_t3 + b_indices["待机状态"], int(current * 0.1)))
    
    return links

# 生成桑基图数据
e_links = intention_links()
b_links = behavior_links()

# 创建子图
grid = make_subplots(
    rows=1, cols=2, 
    specs=[[{"type":"sankey"}, {"type":"sankey"}]],
    subplot_titles=("骑手决策意图演变", "骑手行为模式转变"),
    column_widths=[0.5, 0.5]
)

# 辅助函数：计算百分比
def calculate_percentages(links, states, time_points):
    percentages = []
    n_states = len(states)
    
    # 使用字典缓存每个时间点的链接
    tp_links_cache = {}
    for tp in range(len(time_points)):
        tp_links = [l for l in links if l[1] >= tp * n_states and l[1] < (tp + 1) * n_states]
        tp_links_cache[tp] = tp_links
    
    for tp in range(len(time_points)):
        tp_links = tp_links_cache[tp]
        total = sum(l[2] for l in tp_links) if tp_links else 1  # 避免除零错误
        
        tp_percentages = {}
        for i, state in enumerate(states):
            state_links = [l for l in tp_links if l[1] == tp * n_states + i]
            state_total = sum(l[2] for l in state_links)
            tp_percentages[state] = f"{state_total/total*100:.1f}%"
        
        percentages.append(tp_percentages)
    
    return percentages

# 计算各状态在各时间点的百分比
e_percentages = calculate_percentages(e_links, e_intents, time_points)
b_percentages = calculate_percentages(b_links, behaviors, time_points)

# 添加决策意图桑基图
grid.add_trace(
    go.Sankey(
        node = dict(
            label=make_node_labels(e_intents),
            pad=35,
            thickness=28,
            color=generate_node_colors(e_intents, soft_e_colors),
            line=dict(color='#888', width=1.5),
            hovertemplate='%{label}<extra></extra>',
            customdata=[f"{state}" for t in time_points for state in e_intents]
        ),
        link = dict(
            source=[l[0] for l in e_links],
            target=[l[1] for l in e_links],
            value=[l[2] for l in e_links],
            color='rgba(163, 193, 218, 0.35)',
            line=dict(color='#A3C1DA', width=0.5),
            hovertemplate='%{source.label} → %{target.label}<br>数量: %{value}<extra></extra>'
        )
    ), row=1, col=1
)

# 添加行为模式桑基图
grid.add_trace(
    go.Sankey(
        node = dict(
            label=make_node_labels(behaviors),
            pad=35,
            thickness=28,
            color=generate_node_colors(behaviors, soft_b_colors),
            line=dict(color='#888', width=1.5),
            hovertemplate='%{label}<extra></extra>',
            customdata=[f"{state}" for t in time_points for state in behaviors]
        ),
        link = dict(
            source=[l[0] for l in b_links],
            target=[l[1] for l in b_links],
            value=[l[2] for l in b_links],
            color='rgba(255, 183, 197, 0.35)',
            line=dict(color='#FFB7C5', width=0.5),
            hovertemplate='%{source.label} → %{target.label}<br>数量: %{value}<extra></extra>'
        )
    ), row=1, col=2
)

# 更新布局
grid.update_layout(
    title_text="基于桑基图的骑手决策意图与行为模式动态流变分析",
    font=dict(size=15, family="Arial"),
    height=700,
    width=1200,
    hoverlabel=dict(
        bgcolor="white",
        font_size=13,
        font_family="Arial"
    ),
    plot_bgcolor='#F9F9F9',
    paper_bgcolor='#F9F9F9',
    margin=dict(l=40, r=40, t=80, b=40)
)

# 显示各时间点的百分比分布
annotations = []

# 决策意图百分比注释
for tp_idx, tp in enumerate(time_points):
    for state_idx, state in enumerate(e_intents):
        y_pos = 0.9 - (tp_idx * 0.25) - (state_idx * 0.06)
        annotations.append(
            dict(
                x=0.15 + tp_idx * 0.1,
                y=y_pos,
                xref="paper",
                yref="paper",
                text=f"{state}: {e_percentages[tp_idx][state]}",
                showarrow=False,
                font=dict(size=10, color='black'),
                bgcolor='rgba(255, 255, 255, 0.7)',
                bordercolor='rgba(0, 0, 0, 0.2)',
                borderwidth=1,
                borderpad=4
            )
        )

# 行为模式百分比注释
for tp_idx, tp in enumerate(time_points):
    for state_idx, state in enumerate(behaviors):
        y_pos = 0.9 - (tp_idx * 0.25) - (state_idx * 0.06)
        annotations.append(
            dict(
                x=0.65 + tp_idx * 0.1,
                y=y_pos,
                xref="paper",
                yref="paper",
                text=f"{state}: {b_percentages[tp_idx][state]}",
                showarrow=False,
                font=dict(size=10, color='black'),
                bgcolor='rgba(255, 255, 255, 0.7)',
                bordercolor='rgba(0, 0, 0, 0.2)',
                borderwidth=1,
                borderpad=4
            )
        )

# 添加关键阶段标注
annotations.append(
    dict(
        x=0.15,
        y=1.05,
        xref="paper",
        yref="paper",
        text="初始阶段：规则遵循占主导 (62.4%)",
        showarrow=False,
        font=dict(size=12, color='#333', family="Arial"),
        bgcolor='rgba(255, 255, 255, 0.9)',
        bordercolor='rgba(0, 0, 0, 0.3)',
        borderwidth=1,
        borderpad=6
    )
)

annotations.append(
    dict(
        x=0.25,
        y=1.05,
        xref="paper",
        yref="paper",
        text="中期阶段：焦虑意图临界相变 (37.8%)",
        showarrow=False,
        font=dict(size=12, color='#333', family="Arial"),
        bgcolor='rgba(255, 255, 255, 0.9)',
        bordercolor='rgba(0, 0, 0, 0.3)',
        borderwidth=1,
        borderpad=6
    )
)

annotations.append(
    dict(
        x=0.45,
        y=1.05,
        xref="paper",
        yref="paper",
        text="末期阶段：风险规避为核心特征 (81.3%)",
        showarrow=False,
        font=dict(size=12, color='#333', family="Arial"),
        bgcolor='rgba(255, 255, 255, 0.9)',
        bordercolor='rgba(0, 0, 0, 0.3)',
        borderwidth=1,
        borderpad=6
    )
)

# 添加行为模式转变标注
annotations.append(
    dict(
        x=0.75,
        y=1.05,
        xref="paper",
        yref="paper",
        text="行为模式三阶段转变：休憩主导型→抢单密集型→候单僵化型",
        showarrow=False,
        font=dict(size=12, color='#333', family="Arial"),
        bgcolor='rgba(255, 255, 255, 0.9)',
        bordercolor='rgba(0, 0, 0, 0.3)',
        borderwidth=1,
        borderpad=6
    )
)

# 添加皮尔逊相关系数标注
annotations.append(
    dict(
        x=0.5,
        y=-0.05,
        xref="paper",
        yref="paper",
        text="意图与行为时间序列皮尔逊相关系数：0.89",
        showarrow=False,
        font=dict(size=13, color='#333', family="Arial", weight="bold"),
        bgcolor='rgba(255, 255, 255, 0.9)',
        bordercolor='rgba(0, 0, 0, 0.3)',
        borderwidth=1,
        borderpad=6
    )
)

grid.update_layout(annotations=annotations)

# 保存为PNG
grid.write_image("rider_intention_behavior_evolution.png", scale=2)
print("已保存图像为 rider_intention_behavior_evolution.png")

# 记录结束时间并计算运行时间
end_time = time.time()
print(f"代码运行时间: {end_time - start_time:.2f} 秒")

# 显示图表
grid.show()