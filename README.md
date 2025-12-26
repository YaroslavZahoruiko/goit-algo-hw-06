# Graph Algorithms - Homework 6

A Python project for working with graphs, implementing path-finding algorithms (DFS, BFS, Dijkstra), and analyzing transport networks.

## 📋 Description

This project implements graph algorithms for analyzing a Korean cities transport network. It includes:

- Graph creation and visualization based on geographic coordinates
- Path-finding algorithms: DFS (Depth-First Search) and BFS (Breadth-First Search)
- Shortest path algorithm: Dijkstra's algorithm
- Graph analysis and comparison tools

## 🚀 Features

### Task 1: Graph Creation and Analysis
- Creates a transport network graph representing Korean cities
- Visualizes the graph with geographic coordinates
- Analyzes graph characteristics (vertices, edges, density, diameter, etc.)

### Task 2: DFS and BFS Algorithms
- Implements Depth-First Search (DFS) for path finding
- Implements Breadth-First Search (BFS) for path finding
- Compares results of both algorithms
- Finds all possible paths between cities

### Task 3: Dijkstra's Algorithm
- Implements Dijkstra's algorithm for finding shortest paths with weighted edges
- Compares implementation with NetworkX built-in functions
- Finds shortest paths between all pairs of cities

## 📦 Installation

### Prerequisites
- Python >= 3.11
- [uv](https://github.com/astral-sh/uv) package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd goit-algo-hw-06
```

2. Install dependencies using uv:
```bash
uv sync
```

Or install manually:
```bash
uv pip install networkx matplotlib
```

## 🏗️ Project Structure

```
goit-algo-hw-06/
├── src/
│   └── goit_algo_hw_06/
│       ├── __init__.py
│       ├── main.py                 # Main entry point
│       ├── algorithms/             # Path-finding algorithms
│       │   ├── __init__.py
│       │   ├── bfs.py              # Breadth-First Search
│       │   ├── dfs.py              # Depth-First Search
│       │   └── dijkstra.py         # Dijkstra's algorithm
│       ├── analytics/              # Analysis and comparison tools
│       │   ├── __init__.py
│       │   ├── graph_analysis.py  # Graph characteristics analysis
│       │   ├── bfs_dfs_analysis.py # DFS/BFS comparison
│       │   └── dijkstra_networksx_analysis.py # Dijkstra comparison
│       └── map/                    # Graph creation and visualization
│           ├── __init__.py
│           ├── data.py             # City coordinates and routes
│           ├── build_graph.py      # Graph construction
│           └── visualize_graph.py  # Graph visualization
├── pyproject.toml
└── README.md
```

## 🎯 Usage

### Run the main program:

```bash
uv run python src/goit_algo_hw_06/main.py
```

Or using the installed script:

```bash
uv run goit-algo-hw-06
```

### Program Output

The program will:
1. Create and visualize the transport network graph
2. Analyze graph characteristics
3. Compare DFS and BFS algorithms for different city pairs
4. Find shortest paths using Dijkstra's algorithm
5. Compare results with NetworkX implementation

## 📊 Graph Data

The project uses a transport network of Korean cities:

**Cities:**
- Seoul, Incheon, Daejeon, Gangneung, Daegu, Gwangju, Busan, Ulsan, Pohang

**Features:**
- Geographic coordinates for accurate visualization
- Realistic distances between cities (in kilometers)
- Multiple routes connecting cities

## 🔧 Development

### Code Quality

The project uses:
- **ruff** for linting and code formatting
- Type hints for better code documentation

Run linting:
```bash
uv run ruff check src/goit_algo_hw_06
```

Auto-fix issues:
```bash
uv run ruff check --fix src/goit_algo_hw_06
```

Format code:
```bash
uv run ruff format src/goit_algo_hw_06
```

## 📚 Algorithm Details

### DFS (Depth-First Search)
- Uses recursion (stack-based)
- Explores paths deeply before backtracking
- May find longer paths than optimal
- Faster for finding any path

### BFS (Breadth-First Search)
- Uses a queue
- Explores all vertices at the same distance level
- Always finds the shortest path by number of edges
- Better for finding optimal paths

### Dijkstra's Algorithm
- Uses a priority queue (heap)
- Finds shortest paths considering edge weights
- Optimal for weighted graphs
- Guarantees shortest path when all weights are non-negative

## 🔍 BFS vs DFS Comparison Results

### Key Differences

| Aspect | DFS (Depth-First Search) | BFS (Breadth-First Search) |
|--------|-------------------------|----------------------------|
| **Data Structure** | Stack (recursion) | Queue |
| **Exploration Strategy** | Goes deep into one path before backtracking | Explores all vertices at same distance level |
| **Path Optimality** | May find longer paths | Always finds shortest path by number of edges |
| **Time Complexity** | O(V + E) | O(V + E) |
| **Space Complexity** | O(V) for recursion stack | O(V) for queue |
| **Best Use Case** | Finding any path quickly | Finding shortest unweighted path |

### Comparison Results

When comparing DFS and BFS on the Korean cities transport network:

#### Example: Incheon → Busan

**DFS Result:**
- May find a longer path (e.g., 4-5 edges)
- Explores one complete route before trying alternatives
- Path example: `Incheon → Seoul → Daegu → Busan` (3 edges)
  or `Incheon → Seoul → Gwangju → Busan` (3 edges)

**BFS Result:**
- Always finds the shortest path by number of edges
- Explores all cities at distance 1, then distance 2, etc.
- Guaranteed shortest: `Incheon → Seoul → Busan` (2 edges) if direct connection exists
  or finds the minimum edge path

#### Key Observations

1. **Path Length Differences:**
   - DFS can find paths with **more edges** than necessary
   - BFS **always finds** the path with minimum number of edges
   - When multiple paths exist, DFS may choose a longer one

2. **Why Paths Differ:**
   - **DFS** explores deeply: `Incheon → Seoul → Daegu → Ulsan → Busan` (4 edges)
   - **BFS** explores level by level, finding: `Incheon → Seoul → Busan` (2 edges) if available

3. **Practical Implications:**
   - For **unweighted graphs** (equal edge costs): Use **BFS** for shortest paths
   - For **weighted graphs**: Use **Dijkstra's algorithm** (considers edge weights)
   - For **any path** (not necessarily shortest): **DFS** is often faster

### Example Output

```
DFS AND BFS ALGORITHMS COMPARISON
Path from 'Incheon' to 'Busan'
============================================================

DFS path: ['Incheon', 'Seoul', 'Daegu', 'Busan']
  Path length (edges): 3
  Vertices: Incheon -> Seoul -> Daegu -> Busan

BFS path: ['Incheon', 'Seoul', 'Busan']
  Path length (edges): 2
  Vertices: Incheon -> Seoul -> Busan

Difference:
  DFS found path with 3 edges
  BFS found path with 2 edges

⚠️  Paths are different! BFS always finds the shortest path by number of edges,
   while DFS may find a longer path since it goes deep into the graph.
```

### Conclusion

- **BFS** is optimal for finding shortest paths in unweighted graphs
- **DFS** is useful when you need any path quickly or for graph traversal
- For the transport network, **BFS** provides more efficient routes (fewer transfers)
- **Dijkstra's algorithm** should be used when distances/weights matter

## 🗺️ Visualization

The graph visualization:
- Uses geographic coordinates for accurate city placement
- Shows city names as labels
- Displays distances on edges
- Saves visualization to `transport_network.png`

## 📝 Requirements

- `networkx>=3.0` - Graph data structures and algorithms
- `matplotlib>=3.7.0` - Graph visualization

## 👤 Author

Yaroslav Zahoruiko (yaroslav.zahoruiko@cd.p2h.com)

