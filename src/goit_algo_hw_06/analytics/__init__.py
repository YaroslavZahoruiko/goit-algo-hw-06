"""Analytics module for graph analysis and path comparison."""

from goit_algo_hw_06.analytics.bfs_dfs_analysis import (
    compare_paths,
    find_all_paths_comparison,
)
from goit_algo_hw_06.analytics.dijkstra_networksx_analysis import compare_with_networkx
from goit_algo_hw_06.analytics.graph_analysis import analyze_graph, print_analysis

__all__ = [
    "analyze_graph",
    "compare_paths",
    "compare_with_networkx",
    "find_all_paths_comparison",
    "print_analysis",
]

