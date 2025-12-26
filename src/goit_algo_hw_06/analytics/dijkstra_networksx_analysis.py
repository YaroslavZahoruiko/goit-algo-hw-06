import networkx as nx
from goit_algo_hw_06.algorithms import dijkstra_shortest_path


def compare_with_networkx(G: nx.Graph, start: str, end: str) -> None:
    print("\n" + "=" * 60)
    print("COMPARISON WITH NETWORKX")
    print("=" * 60)

    our_path, our_distance = dijkstra_shortest_path(G, start, end)

    try:
        nx_path = nx.shortest_path(G, start, end, weight="weight")
        nx_distance = nx.shortest_path_length(G, start, end, weight="weight")
    except nx.NetworkXNoPath:
        nx_path = None
        nx_distance = float("inf")

    print("\nOur implementation:")
    if our_path:
        print(f"  Path: {' -> '.join(our_path)}")
        print(f"  Distance: {our_distance:.2f} km")
    else:
        print("  Path not found!")

    print("\nNetworkX implementation:")
    if nx_path:
        print(f"  Path: {' -> '.join(nx_path)}")
        print(f"  Distance: {nx_distance:.2f} km")
    else:
        print("  Path not found!")

    if our_path and nx_path:
        if abs(our_distance - nx_distance) < 0.01:
            print("\n✓ Results match!")
        else:
            print(
                f"\n  Difference in distances: {abs(our_distance - nx_distance):.2f} km"
            )

    print("=" * 60)
