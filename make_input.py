"""
make_input.py (Adrian Chenoweth)
Builds the graphs used by prim.py and visualize.py, and makes sure that they are valid.
Output (agreed interface):
    n         = number of vertices, labeled 0..n-1
    edges     = [(u, v, weight), ...]  each undirected edge once, with u < v
    positions = [(x, y), ...]          one (x, y) per vertex, for drawing
"""

import csv
import math
import os
import random
from collections import deque

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SPARSE_DENSITY = 0.05 
DENSE_DENSITY = 0.80
# Density is the fraction of all possible vertex pairs that become edges.

def _is_connected(n, edges):
    # True if every vertex is reachable from vertex 0 (BFS).
    if n == 0:
        return True
    adj = [[] for _ in range(n)]
    for u, v, _ in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    seen[0] = True
    queue = deque([0])
    count = 1
    while queue:
        x = queue.popleft()
        for y in adj[x]:
            if not seen[y]:
                seen[y] = True
                count += 1
                queue.append(y)
    return count == n


def validate_graph(n, edges, positions):
    # Raise ValueError if the graph is not a valid undirected, connected graph
    if n < 1:
        raise ValueError("graph must have at least one vertex")
    if len(positions) != n:
        raise ValueError(f"expected {n} positions, got {len(positions)}")

    seen_pairs = set()
    for e in edges:
        if len(e) != 3:
            raise ValueError(f"edge {e} is not a (u, v, weight) format")
        u, v, w = e
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"edge {e} uses a vertex outside 0..{n - 1}")
        if u == v:
            raise ValueError(f"The vertex points to itself {u}")
        if u > v:
            raise ValueError(f"edge {e} is not in the right format (u < v)")
        if not math.isfinite(w):
            raise ValueError(f"edge {e} has a weight that is not finite")
        if (u, v) in seen_pairs:
            raise ValueError(f"there exists a duplicate edge between {u} and {v}")
        seen_pairs.add((u, v))

    if not _is_connected(n, edges):
        raise ValueError("graph is not connected, so no spanning tree exists")


def load_ghana_pipeline(vertices_csv=None, edges_csv=None):
   # Loads the Ghana pipeline data from vertices.csv and edges.csv.
   # vertices.csv: name,x,y          edges.csv: from,to,weight
   # Raises an error if the same road appears twice with different weights.
    
    vertices_csv = vertices_csv or os.path.join(DATA_DIR, "vertices.csv") # Path to vertices.csv inside the data directory.
    edges_csv = edges_csv or os.path.join(DATA_DIR, "edges.csv") # Path to edges.csv inside the data directory.


    index = {}
    positions = []
    with open(vertices_csv, newline="") as f:
        for row in csv.DictReader(f):
            if row["name"] in index:
                raise ValueError(f"duplicate vertex name '{row['name']}'")
            index[row["name"]] = len(positions)
            positions.append((float(row["x"]), float(row["y"])))

    weights = {}
    with open(edges_csv, newline="") as f:
        for row in csv.DictReader(f):
            if row["from"] not in index or row["to"] not in index:
                raise ValueError(f"unknown town in edge {row}")
            u, v = index[row["from"]], index[row["to"]]
            key = (min(u, v), max(u, v))
            w = float(row["weight"])
            if key in weights and weights[key] != w:
                raise ValueError(
                    f"asymmetric data: {row['from']}-{row['to']} has weights "
                    f"{weights[key]} and {w}")
            weights[key] = w

    edges = sorted((u, v, w) for (u, v), w in weights.items())
    n = len(positions)
    validate_graph(n, edges, positions)
    return n, edges, positions


def random_points(n, seed=0, size=100.0):
   # n random (x, y) points in a square of side [size].
    rng = random.Random(seed)
    return [(rng.uniform(0, size), rng.uniform(0, size)) for _ in range(n)]


def random_graph(n, density, seed=0, size=100.0):
   # Random connected graph on n random points, weighted by Euclidean distance.

   # The original connections come from a random spanning tree. After that, extra random edges are then
   # added until the target density is reached which is set by density.
    
    if not 0 < density <= 1:
        raise ValueError("density must be in (0, 1]")
    rng = random.Random(seed)
    positions = random_points(n, seed=seed, size=size)

    pairs = set()
    order = list(range(n))
    rng.shuffle(order)
    for i in range(1, n):
        a, b = order[i], order[rng.randrange(i)]
        pairs.add((min(a, b), max(a, b)))

    target = max(n - 1, round(density * n * (n - 1) / 2))
    while len(pairs) < target:
        a, b = rng.sample(range(n), 2)
        pairs.add((min(a, b), max(a, b)))

    edges = []
    for u, v in sorted(pairs):
        (x1, y1), (x2, y2) = positions[u], positions[v]
        edges.append((u, v, round(math.hypot(x2 - x1, y2 - y1), 2)))

    validate_graph(n, edges, positions)
    return n, edges, positions


if __name__ == "__main__":
    n, edges, _ = load_ghana_pipeline()
    print(f"Ghana network: {n} towns, {len(edges)} roads, "
          f"total length {sum(w for _, _, w in edges)} km")
    for label, d in [("sparse", SPARSE_DENSITY), ("dense", DENSE_DENSITY)]:
        n, edges, _ = random_graph(30, d, seed=42)
        print(f"{label}: n={n}, edges={len(edges)}")
