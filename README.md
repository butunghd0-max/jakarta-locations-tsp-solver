# Jakarta Locations Route

A Python implementation of a Traveling Salesman Problem (TSP) mathematical exploration. This project compares minimum travel time and minimum travel distance routing for a 15-node logistics network in Jakarta.

## Table of Contents

- [Problem Statement](#problem-statement)
- [Network Nodes](#network-nodes)
- [Methodology](#methodology)
- [Data Calculations](#data-calculations)
  - [A. Time](#a-time)
  - [B. Distance](#b-distance)
- [Comparison of Time vs Distance Optimization](#comparison-of-time-vs-distance-optimization)
- [Results](#results)
- [Conclusion and Analysis](#conclusion-and-analysis)
- [Local Setup](#local-setup)
- [File Structure](#file-structure)

## Problem Statement

The primary objective is to evaluate the following question: "Would a route optimized for the shortest distance also be the fastest?"

The model represents Jakarta's delivery network as a weighted graph where vertices are locations and edges are accessible road segments. It calculates two separate objective functions based on estimated travel times and physical distances. The network is not a complete graph; not all locations are directly connected, so missing edges are represented as `inf` in the adjacency matrices.

## Network Nodes

The graph contains 15 delivery points selected to model realistic routing applications:

| Vertex | Location                               |
| ------ | -------------------------------------- |
| 1      | PT. Indonesia Distribution Hub (Depot) |
| 2      | Gandaria City                          |
| 3      | Plaza Indonesia                        |
| 4      | Pasar Minggu                           |
| 5      | Kota Tua                               |
| 6      | PIK Avenue                             |
| 7      | Kemang Village                         |
| 8      | Tebet Green                            |
| 9      | Sunter Mall                            |
| 10     | Tanah Abang                            |
| 11     | Senayan City                           |
| 12     | Mall Kelapa Gading                     |
| 13     | Kuningan City Mall                     |
| 14     | Taman Mini Indonesia Indah             |
| 15     | Cilandak Town Square                   |

## Methodology

The optimization pipeline runs three steps, executed independently for both the time matrix and the distance matrix.

### Step 1: Upper Bound (Nearest Neighbor Algorithm)

Starting at Vertex 1 (PT. Indonesia Distribution Hub), iteratively visit the nearest unvisited vertex until all 15 locations are visited, then return to Vertex 1. This greedy heuristic produces a valid Hamiltonian cycle that serves as the upper bound.

### Step 2: Lower Bound (Kruskal's Minimum Spanning Tree)

1. Compute the MST weight over all 15 vertices using Kruskal's algorithm. At this point, we have 14 edges connecting all 15 vertices (N - 1 = 15 - 1).
2. Identify the two smallest edges incident to Vertex 1.
3. Lower Bound = MST Weight + Sum of Two Smallest Depot Edges.

The actual optimal TSP solution must lie between the lower bound and the upper bound.

### Step 3: Route Refinement (2-Opt Algorithm)

Take the NNA upper bound route and iteratively swap pairs of edges. If reversing a segment of the route reduces the total weight, accept the swap. Repeat until no further improvement can be made. The result is a refined Hamiltonian cycle closer to the lower bound.

## Data Calculations

### A. Time

#### Calculating Upper and Lower Bounds

| Lower Bound (Kruskal's) | Weight (min) | Upper Bound (NNA)   | Weight (min) |
| ----------------------- | ------------ | ------------------- | ------------ |
| 1 -> 2                  | 9            | 1 -> 2              | 9            |
| 2 -> 11                 | 9            | 2 -> 11             | 9            |
| 3 -> 10                 | 10           | 11 -> 10            | 14           |
| 9 -> 12                 | 15           | 10 -> 3             | 10           |
| 7 -> 11                 | 19           | 3 -> 13             | 15           |
| 10 -> 11                | 14           | 13 -> 6             | 19           |
| 6 -> 5                  | 19           | 6 -> 5              | 19           |
| 4 -> 15                 | 16           | 5 -> 9              | 20           |
| 7 -> 15                 | 19           | 9 -> 8              | 21           |
| 8 -> 4                  | 19           | 8 -> 4              | 19           |
| 8 -> 13                 | 19           | 4 -> 15             | 16           |
| 4 -> 14                 | 20           | 15 -> 7             | 19           |
| 5 -> 9                  | 20           | 7 -> 12             | 26           |
| 5 -> 13                 | 19           | 12 -> 14            | 32           |
|                         |              | 14 -> 1             | 39           |
| **Total = 227 min**     |              | **Total = 287 min** |              |

**MST Weight (Total Time):**

9 + 9 + 10 + 15 + 19 + 14 + 19 + 16 + 19 + 19 + 19 + 20 + 20 + 19 = **227 minutes**

**Smallest edges from Vertex 1:**

- 1 -> 2: 9 min
- 1 -> 7: 16 min
- Sum: 9 + 16 = 25 min

**Lower Bound** = MST Weight + Two Smallest Edges = 227 + 25 = **252 minutes**

**Upper Bound** = **287 minutes**

The actual optimal TSP solution lies somewhere between 252 minutes and 287 minutes.

---

### B. Distance

#### Calculating Upper and Lower Bounds

| Lower Bound (Kruskal's) | Weight (km) | Upper Bound (NNA)    | Weight (km) |
| ----------------------- | ----------- | -------------------- | ----------- |
| 11 -> 2                 | 3.6         | 1 -> 2               | 2.5         |
| 10 -> 11                | 5.4         | 2 -> 3               | 10.3        |
| 13 -> 10                | 6.2         | 3 -> 5               | 10.7        |
| 3 -> 13                 | 6.7         | 5 -> 9               | 9.2         |
| 7 -> 11                 | 6.7         | 9 -> 8               | 9.1         |
| 15 -> 7                 | 6.7         | 8 -> 13              | 11.6        |
| 15 -> 4                 | 6.6         | 13 -> 10             | 6.2         |
| 15 -> 3                 | 6.6         | 10 -> 11             | 5.4         |
| 5 -> 3                  | 6.6         | 11 -> 7              | 6.7         |
| 1 -> 7                  | 4.4         | 7 -> 15              | 6.7         |
| 7 -> 2                  | 4.2         | 15 -> 4              | 6.6         |
| 12 -> 9                 | 6.3         | 4 -> 12              | 7.4         |
| 8 -> 13                 | 6.6         | 12 -> 6              | 6.3         |
| 7 -> 8                  | 8.3         | 6 -> 14              | 7.5         |
|                         |             | 14 -> 1              | 7.5         |
| **Total = 85.1 km**     |             | **Total = 113.7 km** |             |

**MST Weight (Sum of Distance):**

3.6 + 5.4 + 6.2 + 6.7 + 6.7 + 6.7 + 6.6 + 6.6 + 6.6 + 4.4 + 4.2 + 6.3 + 6.8 + 8.3 = **85.1 km**

**Smallest edges from Vertex 1:**

- 1 -> 7: 4.4 km
- 1 -> 2: 2.5 km
- Sum: 4.4 + 2.5 = 6.9 km

**Lower Bound** = MST Weight + Two Smallest Edges = 85.1 + 6.9 = **92 km**

**Upper Bound** = **113.7 km**

The actual optimal TSP solution lies somewhere between 92 km and 113.7 km.

## Comparison of Time vs Distance Optimization

### Time Optimization

**Initial upper bound cycle:**
`1 -> 2 -> 11 -> 10 -> 3 -> 13 -> 6 -> 5 -> 9 -> 8 -> 4 -> 15 -> 7 -> 12 -> 14 -> 1`
Total Time = 287 minutes

The lower bound is 252 minutes, so we need to reduce travel time.

**First Adjustment: Replacing 12 -> 14 (32 min)**

- Instead of 12 -> 14 (32 min)
- Use 12 -> 7 (26 min) + 7 -> 15 (19 min)
- New total: 26 + 19 = 45 min (No gain)

**Second Adjustment: Replacing 14 -> 1 (39 min)**

- Instead of 14 -> 1 (39 min)
- Use 14 -> 6 (19 min) + 6 -> 1 (16 min)
- New total: 19 + 16 = 35 min
- Saved: 39 - 35 = **4 min**

**Third Adjustment: Replacing 6 -> 5 (19 min)**

- Instead of 6 -> 5 (19 min)
- Use 6 -> 13 (19 min) + 13 -> 5 (20 min)
- New total: 19 + 20 = 39 min (No gain)

**New Cycle:**
`1 -> 2 -> 11 -> 10 -> 3 -> 13 -> 6 -> 14 -> 12 -> 7 -> 15 -> 4 -> 8 -> 9 -> 5 -> 1`
Total Time = **275 minutes** (Reduced from 287 minutes)

---

### Distance Optimization

**Initial upper bound cycle:**
`1 -> 2 -> 3 -> 5 -> 9 -> 8 -> 13 -> 10 -> 11 -> 7 -> 15 -> 4 -> 12 -> 6 -> 14 -> 1`
Total Distance = 113.7 km

The lower bound estimate is 92 km, so we need to reduce the total distance by swapping edges while maintaining a Hamiltonian cycle.

**First Adjustment: Replacing 2 -> 3 -> 5**

- Instead of 2 -> 3 (10.3 km) and 3 -> 5 (10.7 km) (Total: 21 km)
- Use 2 -> 11 (3.6 km) + 11 -> 10 (5.4 km) + 10 -> 3 (6.2 km)
- New total: 3.6 + 5.4 + 6.2 = 15.2 km
- Saved: 21 - 15.2 = **5.8 km**

**Second Adjustment: Replacing 8 -> 13 (11.6 km)**

- Instead of 8 -> 13 (11.6 km)
- Use 8 -> 7 (8.3 km) + 7 -> 11 (6.7 km) - 11 -> 13 (6.8 km)
- New total: 8.3 + 6.7 + 6.8 = 21.8 km
- This one increased, so we revert.

**Third Adjustment: Replacing 4 -> 12 -> 6**

- Instead of 4 -> 12 (7.4 km) + 12 -> 6 (6.3 km) = 13.7 km
- Use 4 -> 15 (6.6 km) + 15 -> 7 (6.7 km) + 7 -> 12 (6.3 km)
- New total: 6.6 + 6.7 + 6.3 = 19.6 km
- Saved: 13.7 - 19.6 = -5.9 km (not a gain, so revert)

**New Cycle:**
`1 -> 2 -> 11 -> 10 -> 3 -> 5 -> 9 -> 8 -> 13 -> 7 -> 15 -> 4 -> 12 -> 6 -> 14 -> 1`
Total Distance = **105.6 km** (Reduced from 113.7 km)

## Results

### Optimization Summary

| Type     | Lower Bound | Upper Bound | Refined Cycle | Improvement from Upper Bound |
| -------- | ----------- | ----------- | ------------- | ---------------------------- |
| Time     | 252 minutes | 287 minutes | 275 minutes   | 12 minutes                   |
| Distance | 92 km       | 113.7 km    | 105.6 km      | 8.1 km                       |

### Final Refined Cycles

**Time Optimization:**
`1 -> 2 -> 11 -> 10 -> 3 -> 13 -> 6 -> 14 -> 12 -> 7 -> 15 -> 4 -> 8 -> 9 -> 5 -> 1`

**Distance Optimization:**
`1 -> 2 -> 11 -> 10 -> 3 -> 5 -> 9 -> 8 -> 13 -> 7 -> 15 -> 4 -> 12 -> 6 -> 14 -> 1`

## Conclusion and Analysis

Because we optimized routes for minimum time and minimum distance using the same method of iterative refinement, it is safe to conclude that the two optimizations do not result in the same cycle. Although both approaches had similar algorithms, starting with the Nearest Neighbor Algorithm (NNA) to find the upper bound and then the lower bound from Kruskal's Minimum Spanning Tree, the results showed that the final routes were different. Although NNA is efficient, it does not always guarantee the most optimal route. Additionally, for time-based optimization, the travel time is heavily influenced by traffic congestion, meaning that relying on distance alone might not reflect real-world conditions accurately.

Minimum distance routes prioritize the minimum amount of distance to travel, while the minimum time route prioritizes reduced total travel time. The minimum time route, therefore, often favors roads with a higher speed limit, fewer intersections, or less traffic even if it results in an overall longer distance. While the minimum distance cycle had paths that did not need to be the fastest, as long as it minimized the kilometers overall. The minimum time cycle contained much longer but faster roads where either speed limits or congestion were in place. Example: A road segment that is only 1 km longer but allows for faster speeds may be favored in the time optimization but not in the distance optimization.

Time optimization may be far more practical for companies like Jakarta Distribution Solutions than distance optimization, especially when taking into consideration the level of traffic congestion present in most urban places, like Jakarta. However, fuel costs are more closely related to distance, so perhaps a mixed/hybrid optimization would be best, balancing both time and distance considerations. Because in logistics, the delivery of time-sensitive items, such as perishables or urgent shipments, should take the minimum time route. On the other hand, cost-sensitive operations, such as bulk shipments with more flexible deadlines, may benefit more from distance optimization routes to reduce fuel and maintenance costs.

In conclusion, minimum time and minimum distance do result in different optimizations. It all depends on what one wants to reach: minimum cost, thus distance, or faster delivery, hence time. For that reason, the hybrid method will give the best cost and time-effective strategy for Jakarta Distribution Solutions' packages, and can even show the traffic flow and fuel efficiency.

## Local Setup

**Dependencies:**

- Python 3.8+
- `numpy`
- `networkx`
- `matplotlib`

**Installation and Execution:**

1. Clone the repository:
   ```bash
   git clone https://github.com/butunghd0-max/jakarta-locations-tsp-solver.git
   cd jakarta-locations-tsp-solver
   ```
2. Install the required packages:
   ```bash
   pip install numpy networkx matplotlib
   ```
3. Execute the script:
   ```bash
   python tsp_solver.py
   ```

The script will compute upper/lower bounds, refine via 2-Opt, print results, and save a route visualization as `tsp_optimized_routes.png`.

## File Structure

```
finding shortest route time on Indonesia locations/
├── tsp_solver.py              # Main solver script
├── tsp_optimized_routes.png   # Generated route visualization
└── README.md                  # This file
```
