from goit_algo_hw_06.algorithms import find_all_shortest_paths, print_shortest_paths
from goit_algo_hw_06.analytics import (
    analyze_graph,
    compare_paths,
    compare_with_networkx,
    find_all_paths_comparison,
    print_analysis,
)
from goit_algo_hw_06.map import build_graph, visualize_graph


def main() -> None:
    G = build_graph()
    visualize_graph(G, "Korean Cities Transport Network")
    print_analysis(analyze_graph(G))

    test_cases = [
        ("Incheon", "Busan"),  # Incheon -> Busan
        ("Seoul", "Pohang"),  # Seoul -> Pohang
        ("Gwangju", "Gangneung"),  # Gwangju -> Gangneung
        ("Gwangju", "Incheon"),  # Gwangju -> Incheon
    ]

    for start, end in test_cases:
        compare_paths(G, start, end)
        find_all_paths_comparison(G, start, end)

    dijkstra_cases = [
        ("Incheon", "Busan"),  # Incheon -> Busan
        ("Seoul", "Pohang"),  # Seoul -> Pohang
        ("Gwangju", "Gangneung"),  # Gwangju -> Gangneung
        ("Gwangju", "Incheon"),  # Gwangju -> Incheon
    ]

    for start, end in dijkstra_cases:
        print_shortest_paths(G, start, end)
        compare_with_networkx(G, start, end)

    all_paths = find_all_shortest_paths(G)
    sorted_paths = sorted(all_paths.items(), key=lambda x: x[1][1])[:10]

    for (start, end), (path, distance) in sorted_paths:
        print(f"{start:15s} -> {end:15s}: {distance:6.2f} km  ({' -> '.join(path)})")


if __name__ == "__main__":
    main()
