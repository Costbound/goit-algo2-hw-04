# graph_visualizer.py
import networkx as nx
import matplotlib.pyplot as plt


def draw_graph(G, flow_value, flow_dict, node_names):
    """Draw the network graph with flow visualization"""

    # Graph visualization with flows
    plt.figure(figsize=(16, 10))

    # Vertex positions (without source and sink for simplicity)
    pos = {
        0: (1, 3),
        1: (3, 3),
        2: (0, 2),
        3: (1.5, 2),
        4: (2.5, 2),
        5: (4, 2),
        6: (-0.5, 0.5),
        7: (0, 0),
        8: (0.5, 0.5),
        9: (1, 0.5),
        10: (1.5, 0),
        11: (2, 0.5),
        12: (2.5, 0.5),
        13: (3, 0),
        14: (3.5, 0.5),
        15: (4, 0.5),
        16: (4.5, 0),
        17: (5, 0.5),
        18: (5.5, 0),
        19: (6, 0.5),
    }

    # Node colors
    node_colors = []
    nodes_to_draw = [n for n in G.nodes() if n not in ["source", "sink"]]
    for node in nodes_to_draw:
        if node <= 1:
            node_colors.append("lightcoral")
        elif node <= 5:
            node_colors.append("lightblue")
        else:
            node_colors.append("lightgreen")

    # Draw nodes
    nx.draw_networkx_nodes(
        G,
        pos,
        nodelist=nodes_to_draw,
        node_color=node_colors,
        node_size=2500,
        alpha=0.9,
    )

    # Draw edges with varying thickness based on flow
    for u, v in G.edges():
        if u != "source" and v != "sink":
            flow = flow_dict[u].get(v, 0)
            capacity = G[u][v]["capacity"]

            if flow > 0:
                width = 1 + (flow / 10)  # Width depends on flow
                alpha = 0.3 + (flow / capacity) * 0.6
                color = "red" if flow == capacity else "gray"
            else:
                # Draw edges with zero flow
                width = 0.5
                alpha = 0.2
                color = "lightgray"

            nx.draw_networkx_edges(
                G,
                pos,
                [(u, v)],
                width=width,
                alpha=alpha,
                edge_color=color,
                arrows=True,
                arrowsize=20,
                connectionstyle="arc3,rad=0.1",
            )

    # Node labels
    labels_to_draw = {k: v for k, v in node_names.items() if k in nodes_to_draw}
    nx.draw_networkx_labels(
        G, pos, labels=labels_to_draw, font_size=8, font_weight="bold"
    )

    # Edge labels (flow/capacity) - now showing all edges including 0 flow
    edge_labels = {}
    for u, v in G.edges():
        if u != "source" and v != "sink":
            flow = flow_dict[u].get(v, 0)
            capacity = G[u][v]["capacity"]
            edge_labels[(u, v)] = f"{flow}/{capacity}"

    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7)

    plt.title(
        f"Flow Visualization in Logistics Network\nMaximum Flow: {flow_value} units",
        fontsize=14,
        fontweight="bold",
    )
    plt.axis("off")
    plt.tight_layout()
    plt.show()
