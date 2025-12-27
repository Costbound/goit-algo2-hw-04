# main.py
import networkx as nx
from console_output import print_results
from graph_visualizer import draw_graph

# Create a directed graph for the maximum flow problem
G = nx.DiGraph()

# Add vertices with names
node_names = {
    "source": "Source",
    "sink": "Sink",
    0: "Terminal 1",
    1: "Terminal 2",
    2: "Storage 1",
    3: "Storage 2",
    4: "Storage 3",
    5: "Storage 4",
    6: "Shop 1",
    7: "Shop 2",
    8: "Shop 3",
    9: "Shop 4",
    10: "Shop 5",
    11: "Shop 6",
    12: "Shop 7",
    13: "Shop 8",
    14: "Shop 9",
    15: "Shop 10",
    16: "Shop 11",
    17: "Shop 12",
    18: "Shop 13",
    19: "Shop 14",
}

# Add edges with capacities
edges = [
    # From source to terminals (unlimited capacity)
    ("source", 0, 1000),
    ("source", 1, 1000),
    # From terminals to storages
    (0, 2, 25),
    (0, 3, 20),
    (0, 4, 15),
    (1, 4, 15),
    (1, 5, 30),
    (1, 3, 35),
    # From storages to shops
    (2, 6, 15),
    (2, 7, 10),
    (2, 8, 20),
    (3, 9, 15),
    (3, 10, 10),
    (3, 11, 25),
    (4, 12, 20),
    (4, 13, 15),
    (4, 14, 10),
    (5, 15, 20),
    (5, 16, 10),
    (5, 17, 15),
    (5, 18, 5),
    (5, 19, 10),
    # From shops to sink (unlimited capacity)
    (6, "sink", 1000),
    (7, "sink", 1000),
    (8, "sink", 1000),
    (9, "sink", 1000),
    (10, "sink", 1000),
    (11, "sink", 1000),
    (12, "sink", 1000),
    (13, "sink", 1000),
    (14, "sink", 1000),
    (15, "sink", 1000),
    (16, "sink", 1000),
    (17, "sink", 1000),
    (18, "sink", 1000),
    (19, "sink", 1000),
]

# Add edges to the graph
for u, v, capacity in edges:
    G.add_edge(u, v, capacity=capacity)

# Use Edmonds-Karp algorithm to find maximum flow
flow_value, flow_dict = nx.maximum_flow(
    G, "source", "sink", flow_func=nx.algorithms.flow.edmonds_karp
)

# Print results to console
print_results(G, flow_value, flow_dict, node_names)

# Draw graph
draw_graph(G, flow_value, flow_dict, node_names)
