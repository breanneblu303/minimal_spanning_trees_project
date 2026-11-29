# Prim's Algorithm for a Gas Pipeline Network

This project implements and demonstrates Prim's algorithm for finding a minimum spanning tree (MST). The motivating example is a gas pipeline network described in a research paper. The project also uses generated graphs to visualize the algorithm and compare its running time on different inputs.

An MST connects every vertex in a connected, undirected, weighted graph while minimizing the sum of the selected edge weights. In the pipeline example, vertices represent locations or junctions and edges represent possible pipeline connections. The meaning and units of each edge weight (for example, length or construction cost) must follow the source paper. An MST is a simplified connectivity/cost model; it does not account for engineering constraints such as flow, pressure, capacity, terrain, or safety.

## Project goals

- Reproduce the relevant graph data from the research paper and document any discrepancy between the paper and the data used.
- Validate that input graphs are undirected, symmetric, and connected before running Prim's algorithm.
- Implement Prim's algorithm and return the MST, its total weight, and a step log.
- Draw the input graph and animate how the MST grows by replaying the step log.
- Measure and discuss running time on the pipeline graph and generated sparse/dense graphs.
- Present a visible result and a short demonstration, as required by Track B.

## Planned files and interfaces

```text
make_input.py   Build and validate pipeline and generated graph inputs
prim.py         Implement Prim's algorithm
visualize.py    Draw graphs, replay the algorithm, and plot timings
```

The shared graph format is:

```python
n = 10
edges = [(0, 1, 84), (1, 2, 145)]  # (u, v, weight)
positions = [(x0, y0), (x1, y1)]  # optional drawing position for each vertex
```

Each undirected edge should appear once in `edges`. The implementation can build adjacency lists from this list. Positions are optional for generated graphs; the visualization can generate positions when none are provided.

The shared result format from `prim.py` is:

```python
mst_edges, total_weight, steps = prim(n, edges, start=0)
```

`mst_edges` contains `(u, v, weight)` tuples, `total_weight` is the sum of those weights, and `steps` records selected edges in order, for example:

```python
steps = [
    ("add_edge", 0, 1, 84),
    ("add_edge", 1, 2, 145),
]
```

For a connected graph with `n` vertices, a successful run should return `n - 1` MST edges. If the graph is disconnected, the function should report a clear error or otherwise document how it handles that input.

## Suggested implementation plan

1. **Confirm and encode the source data.** Record the paper citation, node labels, edge list, weight meaning/units, and any interpretation needed to turn the paper's network into a graph. Explain the reported mismatch and how the project resolves it.
2. **Agree on the interface.** Keep the input and output formats above stable so the visualization can be developed before the algorithm is complete.
3. **Build input generators and validation.** Include the paper's pipeline graph, random point-based graphs, and random sparse/dense graphs. Check vertex ranges, edge weights, symmetry/undirected interpretation, and connectivity.
4. **Implement Prim's algorithm.** Use an adjacency list and a min-priority queue (Python's `heapq` is suitable). Add each selected edge to both the result and the step log. State how ties are handled if relevant.
5. **Create the visualization.** Draw all graph edges lightly, highlight selected MST edges as the steps are replayed, and show the total weight. Also plot measured runtimes for increasing graph sizes or different graph densities.
6. **Prepare the explanation and demonstration.** Explain the algorithm, correctness argument, implementation choices, complexity, difficulties, and what the visualization/timing results show. A live demo or a few slides can be used.

## Algorithm and complexity

Prim's algorithm starts with one vertex and repeatedly chooses the minimum-weight edge that connects a vertex already in the tree to a vertex outside it. It stops after all vertices have been added.

With an adjacency list and a binary min-heap, the expected time complexity is `O((V + E) log V)` and the space complexity is `O(V + E)`, where `V` is the number of vertices and `E` is the number of edges. The report should match the complexity claim to the actual implementation. Runtime plots are empirical measurements and should identify the graph sizes, densities, and measurement method.

## Running the project

The exact commands will be added once the team settles on the entry points. A possible workflow is:

```bash
python visualize.py
```

If plotting uses Matplotlib, install it with:

```bash
python -m pip install matplotlib
```

## Team contributions

- **Person 1 — `make_input.py`:** graph representation, source pipeline data, generated inputs, validation, and the paper-data mismatch.
- **Person 2 — `prim.py`:** Prim's algorithm, output/step log, correctness explanation, complexity, implementation choices, and algorithm-related challenges.
- **Person 3 — `visualize.py`:** graph drawing, animation/replay, runtime measurements and plots, and the visualization/runtime discussion.

Each person's abstract should describe their own contribution and avoid repeating the other members' sections.

## Source and data notes

Add the full paper citation and any dataset/source links here. Do not assume that a pipeline drawing alone provides exact edge weights or coordinates; document how values were obtained or estimated. Clearly label generated graphs as synthetic rather than paper data.
