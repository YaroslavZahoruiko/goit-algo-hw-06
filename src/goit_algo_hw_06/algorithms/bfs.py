import networkx as nx
from typing import List, Optional, Set, Deque
from collections import deque


def bfs_path(G: nx.Graph, start: str, end: str) -> Optional[List[str]]:
    if start not in G or end not in G:
        return None

    if start == end:
        return [start]

    queue: Deque[tuple] = deque([(start, [start])])
    visited: Set[str] = {start}

    while queue:
        current, path = queue.popleft()

        for neighbor in sorted(G.neighbors(current)):
            if neighbor == end:
                return path + [neighbor]

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None
