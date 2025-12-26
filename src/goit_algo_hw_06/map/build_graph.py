import networkx as nx
from goit_algo_hw_06.map.data import CITY_COORDINATES, TRANSPORT_ROUTES


def build_graph() -> nx.Graph:
    G = nx.Graph()
    G.add_nodes_from(CITY_COORDINATES.keys())
    for city1, city2, weight in TRANSPORT_ROUTES:
        G.add_edge(city1, city2, weight=weight)

    return G
