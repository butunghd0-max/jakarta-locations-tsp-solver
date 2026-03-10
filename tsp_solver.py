"""TSP Route Optimization — IB Math AI HL IA
NNA upper bound → Kruskal MST lower bound → 2-Opt refinement.
"""

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from typing import List, Tuple


LOCATIONS: List[str] = [
    "PT. Indonesia Distribution Hub",  # V1 (depot)
    "Gandaria City",
    "Plaza Indonesia",
    "Pasar Minggu",
    "Kota Tua",
    "PIK Avenue",
    "Kemang Village",
    "Tebet Green",
    "Sunter Mall",
    "Tanah Abang",
    "Senayan City",
    "Mall Kelapa Gading",
    "Kuningan City Mall",
    "Taman Mini Indonesia Indah",
    "Cilandak Town Square",
]


SHORT_LABELS: List[str] = [
    "Hub (1)",          "Gandaria (2)",    "Plaza Indo (3)",
    "Ps. Minggu (4)",   "Kota Tua (5)",    "PIK Ave (6)",
    "Kemang (7)",       "Tebet (8)",        "Sunter (9)",
    "Tn. Abang (10)",   "Senayan (11)",     "MKG (12)",
    "Kuningan (13)",    "TMII (14)",        "Cilandak (15)",
]

INF = float("inf")
N = 15

# Diagonal = INF (self-loop), missing edge = INF.
# V1–V2 filled from data; V3–V15 are placeholders.

# fmt: off
time_matrix: List[List[float]] = [
    #    V1   V2   V3   V4   V5   V6   V7   V8   V9  V10  V11  V12  V13  V14  V15
    [  INF,   9,  35,  30,  38,  38,  16,  32,  28,  26,  17,  50,  30,  39,  19],  # V1
    [    9, INF,  27,  37,  30,  32,  20,  24,  37,  20,  10,  44,  22,  35,  22],  # V2
    [   35,  27, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V3  ← fill in
    [   30,  37, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V4  ← fill in
    [   38,  30, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V5  ← fill in
    [   38,  32, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V6  ← fill in
    [   16,  20, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V7  ← fill in
    [   32,  24, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V8  ← fill in
    [   28,  37, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V9  ← fill in
    [   26,  20, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V10 ← fill in
    [   17,  10, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V11 ← fill in
    [   50,  44, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V12 ← fill in
    [   30,  22, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V13 ← fill in
    [   39,  35, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V14 ← fill in
    [   19,  22, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF, INF],  # V15 ← fill in
]

distance_matrix: List[List[float]] = [
    #     V1     V2     V3     V4     V5     V6     V7     V8     V9    V10    V11    V12    V13    V14    V15
    [   INF,   2.5,  12.9,   9.8,  18.0,  24.3,   4.4,  12.0,  29.0,  12.0,   7.4,  33.1,  13.7,  18.8,   7.0],  # V1
    [   2.5,   INF,  10.3,  13.3,  15.3,  19.5,   6.4,  14.0,  26.6,   9.4,   4.8,  30.5,  11.1,  22.6,   9.6],  # V2
    [  12.9,  10.3,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V3  ← fill in
    [   9.8,  13.3,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V4  ← fill in
    [  18.0,  15.3,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V5  ← fill in
    [  24.3,  19.5,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V6  ← fill in
    [   4.4,   6.4,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V7  ← fill in
    [  12.0,  14.0,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V8  ← fill in
    [  29.0,  26.6,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V9  ← fill in
    [  12.0,   9.4,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V10 ← fill in
    [   7.4,   4.8,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V11 ← fill in
    [  33.1,  30.5,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V12 ← fill in
    [  13.7,  11.1,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V13 ← fill in
    [  18.8,  22.6,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V14 ← fill in
    [   7.0,   9.6,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF,   INF],  # V15 ← fill in
]
# fmt: on




def route_total_weight(route: List[int], matrix: List[List[float]]) -> float:
    total = 0.0
    for i in range(len(route) - 1):
        total += matrix[route[i]][route[i + 1]]
    total += matrix[route[-1]][route[0]]
    return total


def route_to_labels(route: List[int]) -> str:
    parts = " -> ".join(str(v + 1) for v in route)
    return f"{parts} -> {route[0] + 1}"




def nearest_neighbor(matrix: List[List[float]], start: int = 0) -> Tuple[List[int], float]:
    n = len(matrix)
    visited = [False] * n
    route: List[int] = [start]
    visited[start] = True
    current = start

    for _ in range(n - 1):
        nearest_dist = INF
        nearest_vertex = -1

        for candidate in range(n):
            if not visited[candidate] and matrix[current][candidate] < nearest_dist:
                nearest_dist = matrix[current][candidate]
                nearest_vertex = candidate

        # If all remaining edges are INF (disconnected graph), pick any unvisited to avoid crash
        if nearest_vertex == -1:
            for candidate in range(n):
                if not visited[candidate]:
                    nearest_vertex = candidate
                    break

        visited[nearest_vertex] = True
        route.append(nearest_vertex)
        current = nearest_vertex

    total = route_total_weight(route, matrix)
    return route, total




def compute_lower_bound(matrix: List[List[float]], depot: int = 0) -> float:
    n = len(matrix)
    G = nx.Graph()
    G.add_nodes_from(range(n))

    for i in range(n):
        for j in range(i + 1, n):
            w = matrix[i][j]
            if w != INF:
                G.add_edge(i, j, weight=w)


    mst = nx.minimum_spanning_tree(G, algorithm="kruskal")
    mst_weight = mst.size(weight="weight")

    # 1-tree LB: MST weight + two cheapest depot edges
    depot_edges = sorted(
        matrix[depot][j] for j in range(n) if j != depot and matrix[depot][j] != INF
    )
    two_smallest = sum(depot_edges[:2])

    return mst_weight + two_smallest




def two_opt(route: List[int], matrix: List[List[float]],
            max_iterations: int = 10_000) -> Tuple[List[int], float]:
    n = len(route)
    best_route = route[:]
    best_cost = route_total_weight(best_route, matrix)
    improved = True
    iteration = 0

    while improved and iteration < max_iterations:
        improved = False
        iteration += 1

        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new_route = (
                    best_route[:i]
                    + best_route[i:j + 1][::-1]
                    + best_route[j + 1:]
                )
                new_cost = route_total_weight(new_route, matrix)

                # 1e-9 epsilon avoids infinite loops from floating-point noise
                if new_cost < best_cost - 1e-9:
                    best_route = new_route
                    best_cost = new_cost
                    improved = True
                    break

            if improved:
                break

    return best_route, best_cost




def plot_route(route: List[int], matrix: List[List[float]],
               title: str, ax: plt.Axes,
               route_color: str = "#2196F3", depot_color: str = "#E91E63") -> None:
    n = len(matrix)


    G_full = nx.Graph()
    G_full.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != INF:
                G_full.add_edge(i, j, weight=matrix[i][j])


    G_tour = nx.DiGraph()
    for k in range(len(route) - 1):
        w = matrix[route[k]][route[k + 1]]
        G_tour.add_edge(route[k], route[k + 1], weight=w)
    G_tour.add_edge(route[-1], route[0], weight=matrix[route[-1]][route[0]])


    pos = nx.circular_layout(G_full)


    nx.draw_networkx_edges(
        G_full, pos, ax=ax,
        edge_color="#DDDDDD", width=0.5, style="dashed", alpha=0.5,
    )


    tour_edges = list(G_tour.edges())
    nx.draw_networkx_edges(
        G_tour, pos, edgelist=tour_edges, ax=ax,
        edge_color=route_color, width=2.5,
        arrows=True, arrowstyle="-|>", arrowsize=16,
        connectionstyle="arc3,rad=0.08", alpha=0.9,  # slight curve so overlapping edges stay visible
    )


    edge_labels = {(u, v): f"{d['weight']:.1f}" for u, v, d in G_tour.edges(data=True)}
    nx.draw_networkx_edge_labels(
        G_tour, pos, edge_labels=edge_labels, ax=ax,
        font_size=6, font_color="#555555", label_pos=0.35,
    )


    node_colors = [depot_color if v == 0 else "#FFFFFF" for v in range(n)]
    node_edge_colors = [depot_color if v == 0 else route_color for v in range(n)]

    nx.draw_networkx_nodes(
        G_full, pos, ax=ax,
        node_color=node_colors, node_size=500,
        edgecolors=node_edge_colors, linewidths=2.0,
    )


    labels = {i: SHORT_LABELS[i] for i in range(n)}
    nx.draw_networkx_labels(
        G_full, pos, labels=labels, ax=ax,
        font_size=6.5, font_weight="bold", font_color="#333333",
    )


    total = route_total_weight(route, matrix)
    ax.set_title(f"{title}\nTotal = {total:.2f}", fontsize=12, fontweight="bold", pad=14)
    ax.axis("off")


def visualize_results(
    time_route: List[int], time_matrix: List[List[float]],
    dist_route: List[int], dist_matrix: List[List[float]],
) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    fig.suptitle(
        "TSP Route Optimization — Jakarta Logistics Network (15 Vertices)",
        fontsize=16, fontweight="bold", y=0.98,
    )

    plot_route(time_route, time_matrix,
               "Time Optimization (minutes)", ax1,
               route_color="#1565C0", depot_color="#E91E63")

    plot_route(dist_route, dist_matrix,
               "Distance Optimization (km)", ax2,
               route_color="#2E7D32", depot_color="#E91E63")


    depot_patch = mpatches.Patch(color="#E91E63", label="Depot (V1)")
    time_patch = mpatches.Patch(color="#1565C0", label="Time Route")
    dist_patch = mpatches.Patch(color="#2E7D32", label="Distance Route")
    fig.legend(
        handles=[depot_patch, time_patch, dist_patch],
        loc="lower center", ncol=3, fontsize=11,
        frameon=True, edgecolor="#CCCCCC", fancybox=True,
    )

    plt.tight_layout(rect=[0, 0.04, 1, 0.95])
    plt.savefig("tsp_optimized_routes.png", dpi=200, bbox_inches="tight")
    print("  [SAVED] Figure saved to tsp_optimized_routes.png")
    plt.show()




def solve_tsp(
    matrix: List[List[float]], label: str
) -> Tuple[List[int], float]:
    sep  = "=" * 72
    sub  = "-" * 72
    unit = "minutes" if "TIME" in label.upper() else "km"

    print(f"\n{sep}")
    print(f"  TSP OPTIMIZATION -- {label}")
    print(f"{sep}")


    nna_route, nna_cost = nearest_neighbor(matrix, start=0)

    print(f"\n  [STEP 1]  UPPER BOUND -- Nearest Neighbor Algorithm")
    print(f"  {sub}")
    print(f"  Route : {route_to_labels(nna_route)}")
    print(f"  Cost  : {nna_cost:.2f} {unit}")


    lb = compute_lower_bound(matrix, depot=0)

    print(f"\n  [STEP 2]  LOWER BOUND -- Kruskal's MST + Depot Edges")
    print(f"  {sub}")
    print(f"  MST-based Lower Bound : {lb:.2f} {unit}")


    opt_route, opt_cost = two_opt(nna_route, matrix)

    print(f"\n  [STEP 3]  REFINED ROUTE -- 2-Opt Optimization")
    print(f"  {sub}")
    print(f"  Route : {route_to_labels(opt_route)}")
    print(f"  Cost  : {opt_cost:.2f} {unit}")


    improvement = nna_cost - opt_cost
    pct = (improvement / nna_cost) * 100 if nna_cost else 0.0

    print(f"\n  [SUMMARY]")
    print(f"  {sub}")
    print(f"  Upper Bound (NNA)  : {nna_cost:>10.2f} {unit}")
    print(f"  Lower Bound (MST)  : {lb:>10.2f} {unit}")
    print(f"  Refined (2-Opt)    : {opt_cost:>10.2f} {unit}")
    print(f"  Improvement        : {improvement:>10.2f} {unit}  ({pct:.1f}%)")
    gap = opt_cost - lb
    print(f"  Gap to Lower Bound : {gap:>10.2f} {unit}")
    print(f"{sep}")


    print(f"\n  REFINED ROUTE (with location names):")
    for step_idx, v in enumerate(opt_route):
        print(f"    {step_idx + 1:>2}. [V{v + 1:>2}] {LOCATIONS[v]}")
    print(f"     -> Return to [V{opt_route[0] + 1:>2}] {LOCATIONS[opt_route[0]]}")
    print()

    return opt_route, opt_cost




def main() -> None:

    banner = (
        "\n"
        "+========================================================================+\n"
        "|   TSP SOLVER -- Jakarta Logistics Network (15 Vertices)                |\n"
        "|   Nearest Neighbor -> MST Lower Bound -> 2-Opt Refinement              |\n"
        "|   IB Math AI HL Internal Assessment                                    |\n"
        "+========================================================================+\n"
    )
    print(banner)


    time_route, time_cost = solve_tsp(time_matrix, "TIME (minutes)")


    dist_route, dist_cost = solve_tsp(distance_matrix, "DISTANCE (km)")


    _, nna_time = nearest_neighbor(time_matrix)
    lb_time = compute_lower_bound(time_matrix)

    _, nna_dist = nearest_neighbor(distance_matrix)
    lb_dist = compute_lower_bound(distance_matrix)

    print("\n+========================================================================+")
    print("|                        SIDE-BY-SIDE COMPARISON                         |")
    print("+========================================================================+")
    print(f"|  {'Metric':<30} {'Time (min)':>16} {'Distance (km)':>16}   |")
    print("+------------------------------------------------------------------------+")
    print(f"|  {'Upper Bound (NNA)':<30} {nna_time:>16.2f} {nna_dist:>16.2f}   |")
    print(f"|  {'Lower Bound (MST)':<30} {lb_time:>16.2f} {lb_dist:>16.2f}   |")
    print(f"|  {'Refined (2-Opt)':<30} {time_cost:>16.2f} {dist_cost:>16.2f}   |")
    print(f"|  {'NNA -> 2-Opt Improvement':<30} {nna_time - time_cost:>16.2f} {nna_dist - dist_cost:>16.2f}   |")
    print("+========================================================================+\n")


    print("  Generating route visualizations...")
    visualize_results(time_route, time_matrix, dist_route, distance_matrix)


if __name__ == "__main__":
    main()
