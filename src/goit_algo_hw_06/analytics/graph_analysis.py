import networkx as nx
from typing import Dict


def analyze_graph(G: nx.Graph) -> Dict:
    analysis = {
        "num_vertices": G.number_of_nodes(),
        "num_edges": G.number_of_edges(),
        "vertex_degrees": dict(G.degree()),
        "avg_degree": sum(dict(G.degree()).values()) / G.number_of_nodes(),
        "density": nx.density(G),
        "diameter": nx.diameter(G) if nx.is_connected(G) else "Graph is not connected",
        "radius": nx.radius(G) if nx.is_connected(G) else "Graph is not connected",
        "center": nx.center(G) if nx.is_connected(G) else [],
    }

    return analysis


def print_analysis(analysis: Dict) -> None:
    print("\n" + "=" * 60)
    print("TRANSPORT NETWORK GRAPH ANALYSIS")
    print("=" * 60)
    print(f"Number of vertices (stations): {analysis['num_vertices']}")
    print(f"Number of edges (routes): {analysis['num_edges']}")
    print(f"Average vertex degree: {analysis['avg_degree']:.2f}")
    print(f"Graph density: {analysis['density']:.3f}")
    print(f"Graph diameter: {analysis['diameter']}")
    print(f"Graph radius: {analysis['radius']}")
    print(f"Graph center: {analysis['center']}")

    print("\nVertex degrees:")
    print("-" * 60)
    sorted_degrees = sorted(
        analysis["vertex_degrees"].items(), key=lambda x: x[1], reverse=True
    )
    for vertex, degree in sorted_degrees:
        print(f"  {vertex:20s}: {degree}")
