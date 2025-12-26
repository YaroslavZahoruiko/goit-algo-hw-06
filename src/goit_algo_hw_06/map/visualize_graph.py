import networkx as nx
import matplotlib.pyplot as plt
from typing import Dict, Tuple
from goit_algo_hw_06.map.data import CITY_COORDINATES


def get_geographic_layout(G: nx.Graph) -> Dict[str, Tuple[float, float]]:
    pos = {}

    longitudes = [coord[0] for coord in CITY_COORDINATES.values()]
    latitudes = [coord[1] for coord in CITY_COORDINATES.values()]

    min_lon, max_lon = min(longitudes), max(longitudes)
    min_lat, max_lat = min(latitudes), max(latitudes)

    for city in G.nodes():
        if city in CITY_COORDINATES:
            lon, lat = CITY_COORDINATES[city]
            x = (
                ((lon - min_lon) / (max_lon - min_lon)) * 10
                if max_lon != min_lon
                else 5
            )
            y = (
                ((lat - min_lat) / (max_lat - min_lat)) * 10
                if max_lat != min_lat
                else 5
            )
            pos[city] = (x, y)

    return pos


def visualize_graph(
    G: nx.Graph, title: str = "Korean Cities Transport Network"
) -> None:
    plt.figure(figsize=(16, 12))

    pos = get_geographic_layout(G)
    nx.draw_networkx_edges(G, pos, alpha=0.6, width=2, edge_color="gray", style="solid")
    nx.draw_networkx_nodes(
        G,
        pos,
        node_color="lightblue",
        node_size=2500,
        alpha=0.9,
        edgecolors="darkblue",
        linewidths=2,
    )
    nx.draw_networkx_labels(
        G, pos, font_size=10, font_weight="bold", font_color="black"
    )

    edge_labels = nx.get_edge_attributes(G, "weight")
    formatted_labels = {k: f"{v} km" for k, v in edge_labels.items()}
    nx.draw_networkx_edge_labels(
        G,
        pos,
        formatted_labels,
        font_size=8,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7),
    )

    plt.title(title, fontsize=16, fontweight="bold", pad=20)
    plt.axis("off")
    plt.tight_layout()

    plt.savefig("transport_network.png", dpi=300, bbox_inches="tight")
    print("Graph saved to file 'transport_network.png'")

    plt.show()
