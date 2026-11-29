"""Prim's algorithm for a connected, weighted, undirected graph.

The graph is supplied as a vertex count and an edge list. Each undirected edge
is listed once as ``(u, v, weight)``. The function returns the minimum spanning
tree edges, their total weight, and an ordered log suitable for visualization.
"""

from __future__ import annotations

import heapq
import math
from numbers import Real
from typing import Iterable, TypeAlias


Edge: TypeAlias = tuple[int, int, Real]
Step: TypeAlias = tuple[str, int, int, Real]


def prim(
    n: int,
    edges: Iterable[Edge],
    start: int = 0,
) -> tuple[list[Edge], Real, list[Step]]:
    """Return a minimum spanning tree using Prim's algorithm.

    Args:
        n: Number of vertices. Vertices are labeled ``0`` through ``n - 1``.
        edges: Undirected edges, each represented once as ``(u, v, weight)``.
            Parallel edges are allowed. Self-loops are ignored.
        start: Vertex from which to grow the tree. Changing this value can
            change the order of the steps, but not the MST's minimum total
            weight.

    Returns:
        A tuple ``(mst_edges, total_weight, steps)``. Each MST edge is stored
        as ``(parent_vertex, newly_added_vertex, weight)``. Each step is stored
        as ``("add_edge", parent_vertex, newly_added_vertex, weight)``.
        For a graph with one vertex, the result is ``([], 0, [])``.

    Raises:
        TypeError: If ``n``, ``start``, or an edge has an invalid type.
        ValueError: If the graph has no vertices, ``start`` or an edge
            endpoint is out of range, an edge has an invalid weight, or the
            graph is disconnected.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n <= 0:
        raise ValueError("n must be at least 1")

    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError("start must be an integer")
    if not 0 <= start < n:
        raise ValueError(f"start must be between 0 and {n - 1}")

    adjacency: list[list[tuple[int, Real]]] = [[] for _ in range(n)]
    for index, edge in enumerate(edges):
        try:
            u, v, weight = edge
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"edge {index} must contain exactly (u, v, weight)"
            ) from exc

        if isinstance(u, bool) or not isinstance(u, int):
            raise TypeError(f"edge {index}: u must be an integer")
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError(f"edge {index}: v must be an integer")
        if not (0 <= u < n) or not (0 <= v < n):
            raise ValueError(
                f"edge {index} has endpoint outside the range 0..{n - 1}"
            )
        if isinstance(weight, bool) or not isinstance(weight, Real):
            raise TypeError(f"edge {index}: weight must be a real number")
        if isinstance(weight, float) and not math.isfinite(weight):
            raise ValueError(f"edge {index}: weight must be finite")

        # An undirected edge can be traversed in either direction.
        adjacency[u].append((v, weight))
        adjacency[v].append((u, weight))

    visited = {start}
    # Entries are (weight, source vertex, destination vertex). The vertex
    # fields provide deterministic tie-breaking when edge weights are equal.
    candidates: list[tuple[Real, int, int]] = []
    for neighbor, weight in adjacency[start]:
        if neighbor != start:
            heapq.heappush(candidates, (weight, start, neighbor))

    mst_edges: list[Edge] = []
    steps: list[Step] = []
    total_weight: Real = 0

    while candidates and len(visited) < n:
        weight, u, v = heapq.heappop(candidates)

        # Ignore stale candidates that now point inside the tree.
        if v in visited:
            continue

        visited.add(v)
        mst_edges.append((u, v, weight))
        steps.append(("add_edge", u, v, weight))
        total_weight += weight

        for neighbor, next_weight in adjacency[v]:
            if neighbor not in visited:
                heapq.heappush(candidates, (next_weight, v, neighbor))

    if len(visited) != n:
        raise ValueError(
            f"graph is disconnected: reached {len(visited)} of {n} vertices"
        )

    return mst_edges, total_weight, steps
