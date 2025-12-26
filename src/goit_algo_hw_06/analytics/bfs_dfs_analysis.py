import networkx as nx
from goit_algo_hw_06.algorithms import bfs_path, dfs_path


def compare_paths(G: nx.Graph, start: str, end: str) -> None:
    print("\n" + "=" * 60)
    print("DFS AND BFS ALGORITHMS COMPARISON")
    print(f"Path from '{start}' to '{end}'")
    print("=" * 60)

    dfs_result = dfs_path(G, start, end)
    bfs_result = bfs_path(G, start, end)

    print(f"\nDFS path: {dfs_result}")
    if dfs_result:
        print(f"  Path length (edges): {len(dfs_result) - 1}")
        print(f"  Vertices: {' -> '.join(dfs_result)}")

    print(f"\nBFS path: {bfs_result}")
    if bfs_result:
        print(f"  Path length (edges): {len(bfs_result) - 1}")
        print(f"  Vertices: {' -> '.join(bfs_result)}")

    if dfs_result and bfs_result:
        print("\nDifference:")
        print(f"  DFS found path with {len(dfs_result) - 1} edges")
        print(f"  BFS found path with {len(bfs_result) - 1} edges")

        if len(dfs_result) != len(bfs_result):
            print(
                "\n  Paths are different! BFS always finds the shortest path by number of edges,"
            )
            print(
                "   while DFS may find a longer path since it goes deep into the graph."
            )
        else:
            print("\n✓ Both algorithms found a path of the same length.")

    print("\n" + "-" * 60)


def find_all_paths_comparison(G: nx.Graph, start: str, end: str) -> None:
    print(f"\nAll possible paths from '{start}' to '{end}':")
    print("-" * 60)

    all_paths = list(nx.all_simple_paths(G, start, end))

    if not all_paths:
        print("No paths found!")
        return

    all_paths.sort(key=len)

    for i, path in enumerate(all_paths, 1):
        print(f"Path {i}: {' -> '.join(path)} (length: {len(path) - 1} edges)")

    print(f"\nShortest path has {len(all_paths[0]) - 1} edge(s)")
    print(f"BFS found path with {len(bfs_path(G, start, end)) - 1} edge(s)")
