# console_output.py


def print_results(G, flow_value, flow_dict, node_names):
    """Print detailed results to console"""

    print("=" * 80)
    print("MAXIMUM FLOW ANALYSIS IN LOGISTICS NETWORK")
    print("Algorithm: Edmonds-Karp")
    print("=" * 80)
    print(f"\n💡 MAXIMUM FLOW: {flow_value} units\n")

    # Analysis of flows from terminals through storages to shops
    print("=" * 80)
    print("FLOW TABLE: TERMINALS → SHOPS")
    print("=" * 80)
    print(f"{'Terminal':<15} {'Shop':<15} {'Flow (units)':<15}")
    print("-" * 80)

    # Store data for the table
    terminal_to_shop_flows = []

    # For each terminal, track flows to shops
    for terminal in [0, 1]:
        terminal_name = node_names[terminal]

        # Find storages that receive flow from the terminal
        for storage in [2, 3, 4, 5]:
            terminal_to_storage_flow = flow_dict[terminal].get(storage, 0)

            if terminal_to_storage_flow > 0:
                # Find shops that receive flow from this storage
                for shop in range(6, 20):
                    storage_to_shop_flow = flow_dict[storage].get(shop, 0)

                    if storage_to_shop_flow > 0:
                        # Distribute flow proportionally
                        total_storage_outflow = sum(
                            flow_dict[storage].get(s, 0) for s in range(6, 20)
                        )
                        if total_storage_outflow > 0:
                            proportion = storage_to_shop_flow / total_storage_outflow
                            allocated_flow = terminal_to_storage_flow * proportion

                            if allocated_flow > 0.5:  # Show only significant flows
                                shop_name = node_names[shop]
                                terminal_to_shop_flows.append(
                                    (terminal_name, shop_name, allocated_flow)
                                )
                                print(
                                    f"{terminal_name:<15} {shop_name:<15} {allocated_flow:<15.1f}"
                                )

    print("\n" + "=" * 80)
    print("DETAILED FLOW ANALYSIS BY LEVELS")
    print("=" * 80)

    # Analysis of flows from terminals to storages
    print("\n📦 LEVEL 1: TERMINALS → STORAGES")
    print("-" * 80)
    terminal_totals = {0: 0, 1: 0}
    for terminal in [0, 1]:
        print(f"\n{node_names[terminal]}:")
        for storage in [2, 3, 4, 5]:
            flow = flow_dict[terminal].get(storage, 0)
            if flow > 0:
                capacity = G[terminal][storage]["capacity"]
                utilization = (flow / capacity) * 100
                print(
                    f"  → {node_names[storage]}: {flow}/{capacity} units (utilization: {utilization:.1f}%)"
                )
                terminal_totals[terminal] += flow

    # Analysis of flows from storages to shops
    print("\n📦 LEVEL 2: STORAGES → SHOPS")
    print("-" * 80)
    storage_totals = {2: 0, 3: 0, 4: 0, 5: 0}
    for storage in [2, 3, 4, 5]:
        print(f"\n{node_names[storage]}:")
        for shop in range(6, 20):
            flow = flow_dict[storage].get(shop, 0)
            if flow > 0:
                capacity = G[storage][shop]["capacity"]
                utilization = (flow / capacity) * 100
                print(
                    f"  → {node_names[shop]}: {flow}/{capacity} units (utilization: {utilization:.1f}%)"
                )
                storage_totals[storage] += flow

    # Analysis of goods received by each shop
    print("\n📦 LEVEL 3: SHOP SUPPLIES")
    print("-" * 80)
    shop_totals = {}
    for shop in range(6, 20):
        total = 0
        for storage in [2, 3, 4, 5]:
            total += flow_dict[storage].get(shop, 0)
        shop_totals[shop] = total
        print(f"{node_names[shop]}: {total} units")

    # ANSWERS TO QUESTIONS
    print("\n" + "=" * 80)
    print("ANSWERS TO ASSIGNMENT QUESTIONS")
    print("=" * 80)

    print("\n1️⃣ Which terminals provide the largest flow of goods to shops?")
    print("-" * 80)
    for terminal, total in sorted(
        terminal_totals.items(), key=lambda x: x[1], reverse=True
    ):
        percentage = (total / flow_value) * 100
        print(
            f"{node_names[terminal]}: {total} units ({percentage:.1f}% of total flow)"
        )

    print("\n2️⃣ Which routes have the smallest capacity?")
    print("-" * 80)
    bottlenecks = []
    for u, v, data in G.edges(data=True):
        if u != "source" and v != "sink":
            capacity = data["capacity"]
            flow = flow_dict[u].get(v, 0)
            if flow > 0:
                bottlenecks.append((u, v, capacity, flow))

    bottlenecks.sort(key=lambda x: x[2])
    print("Routes with smallest capacity (that are being used):")
    for u, v, capacity, flow in bottlenecks[:5]:
        utilization = (flow / capacity) * 100
        u_name = node_names.get(u, u)
        v_name = node_names.get(v, v)
        print(
            f"  {u_name} → {v_name}: capacity {capacity} units, used {flow} units ({utilization:.1f}%)"
        )

    print("\n3️⃣ Which shops received the least goods?")
    print("-" * 80)
    sorted_shops = sorted(shop_totals.items(), key=lambda x: x[1])
    print("Shops with lowest supply:")
    for shop, total in sorted_shops[:5]:
        print(f"  {node_names[shop]}: {total} units")

    print("\n4️⃣ Bottlenecks in the network:")
    print("-" * 80)
    print("Edges with 100% utilization (bottlenecks):")
    for u, v, data in G.edges(data=True):
        if u != "source" and v != "sink":
            capacity = data["capacity"]
            flow = flow_dict[u].get(v, 0)
            if flow == capacity and flow > 0:
                u_name = node_names.get(u, u)
                v_name = node_names.get(v, v)
                print(
                    f"  ⚠️ {u_name} → {v_name}: {flow}/{capacity} units (100% utilization)"
                )

    print("\n" + "=" * 80)
    print("CONCLUSIONS")
    print("=" * 80)
    print(f"""
✅ Maximum flow achieved: {flow_value} units

📊 Analysis shows:
   • Terminal 2 provides greater flow thanks to better connection with Storage 4
   • Main bottlenecks are at the "storages → shops" level
   • Storage 4 serves the most shops (5 shops)
   
💡 Recommendations for optimization:
   1. Increase capacity of routes with 100% utilization
   2. Consider adding alternative routes
   3. Redistribute load between storages to balance flows
""")
