import plotly.graph_objects as go

def draw_double_sankey(
    # 左侧 Sankey
    nodes_left, sources_left, targets_left, values_left, title_left,
    # 右侧 Sankey
    nodes_right, sources_right, targets_right, values_right, title_right,
    # 输出配置
    output_path='double_sankey.png',
    width=1200, height=600,
    font_family='Times New Roman', font_size=12,
    gap_between_sankeys=0.04 # 默认间距
):
    # 公共节点池（为保证两图独立，左图和右图节点需分区）
    all_nodes = nodes_left + nodes_right
    # 构建左图索引：0 到 len(nodes_left)-1
    offset_right = len(nodes_left)
    # 构造两个 sankey trace
    sankey_left = go.Sankey(
    # 通用节点和链接样式
    common_node_style = dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5)
    ),
    common_link_style = dict(
        color="rgba(0,0,0,0.2)" # 默认链接颜色，可根据需要调整
    )

    # 计算左右桑基图的水平范围
    total_width = 1.0
    gap_width = gap_between_sankeys # 桑基图之间的间距
    sankey_width = (total_width - gap_width) / 2

    sankey_left = go.Sankey(
        node = dict(
            **common_node_style,
            label = nodes_left,
            color = "rgba(31, 119, 180,0.8)", # 左侧桑基图节点颜色
        ),
        link = dict(
            **common_link_style,
            source = sources_left,
            target = targets_left,
            value  = values_left,
            color = "rgba(31, 119, 180,0.4)" # 左侧桑基图链接颜色
        ),
        domain = dict(x=[0.0, sankey_width], y=[0,1]),
        arrangement='fixed'
    )

    sankey_right = go.Sankey(
        node = dict(
            **common_node_style,
            label = nodes_right,
            color = "rgba(255, 127, 14,0.8)", # 右侧桑基图节点颜色
        ),
        link = dict(
            **common_link_style,
            source = [s + offset_right for s in sources_right],
            target = [t + offset_right for t in targets_right],
            value  = values_right,
            color = "rgba(255, 127, 14,0.4)" # 右侧桑基图链接颜色
        ),
        domain = dict(x=[sankey_width + gap_width, total_width], y=[0,1]),
        arrangement='fixed'
    )

    fig = go.Figure(data=[sankey_left, sankey_right])

    # 标题与布局
    fig.update_layout(
        title_text = "Rider Intentions vs. Behaviors (30 day span)",
        font = dict(family=font_family, size=font_size),
        template = 'simple_white',
        annotations=[
            dict(x=sankey_width / 2, y=1.05, text=title_left, showarrow=False, font=dict(family=font_family, size=font_size+2)),
            dict(x=sankey_width + gap_width + sankey_width / 2, y=1.05, text=title_right, showarrow=False, font=dict(family=font_family, size=font_size+2)),
        ]
    )

    # 导出为 PNG（需要 kaleido）
    fig.write_image(output_path, width=width, height=height)
    print(f"Saved figure to {output_path}")

if __name__ == "__main__":
    # ——— 示例数据，请替换为你自己的数据 ———
    nodes_L = ["Day 1–10: Anxiety", "Day 11–20: Neutral", "Day 21–30: Aggressive", "Day 1–10: Depressed", "Day 11–20: Excited"]
    src_L   = [0, 1, 2, 0, 3]
    tgt_L   = [1, 2, 3, 4, 2]
    val_L   = [15, 10, 5, 8, 12]

    nodes_R = ["Day 1–10: Idle", "Day 11–20: Active", "Day 21–30: Rest", "Day 1–10: Waiting", "Day 11–20: Engaged"]
    src_R   = [0, 1, 2, 0, 3]
    tgt_R   = [1, 2, 3, 4, 2]
    val_R   = [12, 9, 7, 10, 11]
    # ——————————————————————————————

    draw_double_sankey(
        nodes_left=nodes_L, sources_left=src_L, targets_left=tgt_L, values_left=val_L, title_left="Intentions over 30 days",
        nodes_right=nodes_R, sources_right=src_R, targets_right=tgt_R, values_right=val_R, title_right="Behaviors over 30 days",
        output_path="sankey_optimized.png",
        width=1400, height=700,
        font_family="Times New Roman", font_size=14,
        gap_between_sankeys=0.08 # 示例间距
    )
