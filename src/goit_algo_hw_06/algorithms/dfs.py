import networkx as nx
from typing import List, Optional, Set


def dfs_path(G: nx.Graph, start: str, end: str) -> Optional[List[str]]:
    visited: Set[str] = set()
    path: List[str] = []

    def dfs_recursive(node: str) -> bool:
        if node == end:
            path.append(node)
            return True

        visited.add(node)
        path.append(node)

        for neighbor in sorted(G.neighbors(node)):
            if neighbor not in visited:
                if dfs_recursive(neighbor):
                    return True

        path.pop()
        return False

    if start not in G or end not in G:
        return None

    if dfs_recursive(start):
        return path
    return None
