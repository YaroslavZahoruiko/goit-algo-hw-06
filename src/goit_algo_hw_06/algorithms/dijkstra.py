import networkx as nx
from typing import Dict, List, Tuple, Optional
import heapq


def dijkstra_shortest_path(
    G: nx.Graph, start: str, end: str
) -> Tuple[Optional[List[str]], float]:
    if start not in G or end not in G:
        return None, float("inf")

    if start == end:
        return [start], 0.0

    distances: Dict[str, float] = {node: float("inf") for node in G.nodes()}
    distances[start] = 0.0
    previous: Dict[str, Optional[str]] = {node: None for node in G.nodes()}
    visited: set = set()

    # Priority queue: (distance, vertex)
    priority_queue = [(0.0, start)]

    while priority_queue:
        current_dist, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        # If reached the end vertex
        if current == end:
            break

        # Update distances to neighbors
        for neighbor in G.neighbors(current):
            if neighbor in visited:
                continue

            # Get edge weight (default 1.0)
            edge_weight = G[current][neighbor].get("weight", 1.0)
            new_dist = current_dist + edge_weight

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(priority_queue, (new_dist, neighbor))

    # Reconstruct path
    if distances[end] == float("inf"):
        return None, float("inf")

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path, distances[end]


def find_all_shortest_paths(
    G: nx.Graph,
) -> Dict[Tuple[str, str], Tuple[List[str], float]]:
    all_paths = {}
    nodes = list(G.nodes())

    for i, start in enumerate(nodes):
        for end in nodes[i + 1 :]:
            path, distance = dijkstra_shortest_path(G, start, end)
            if path:
                all_paths[(start, end)] = (path, distance)

    return all_paths


def print_shortest_paths(G: nx.Graph, start: str = None, end: str = None) -> None:
    print("\n" + "=" * 60)
    print("DIJKSTRA'S ALGORITHM - SHORTEST PATHS")
    print("=" * 60)

    if start and end:
        path, distance = dijkstra_shortest_path(G, start, end)
        print(f"\nPath from '{start}' to '{end}':")
        print("-" * 60)
        if path:
            print(f"  Path: {' -> '.join(path)}")
            print(f"  Distance: {distance:.2f} km")
            print(f"  Number of edges: {len(path) - 1}")
        else:
            print("  Path not found!")
    else:
        print("\nShortest paths between all pairs of vertices:")
        print("-" * 60)

        all_paths = find_all_shortest_paths(G)
        sorted_paths = sorted(all_paths.items(), key=lambda x: x[1][1])

        for (start_node, end_node), (path, distance) in sorted_paths:
            print(f"\n{start_node} -> {end_node}:")
            print(f"  Path: {' -> '.join(path)}")
            print(f"  Distance: {distance:.2f} km")

    print("=" * 60)
