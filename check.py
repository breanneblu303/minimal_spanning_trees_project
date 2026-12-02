from make_input import load_ghana_pipeline, random_graph
from prim import prim

def kruskal_total(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
    return total

# Ghana: the paper says 1,590 km
n, edges, _ = load_ghana_pipeline()
mst, total, steps = prim(n, edges)
assert total == 1590, total
assert len(mst) == n - 1
print("Ghana OK:", total)

# Random graphs: Prim must match Kruskal on every one
for seed in range(20):
    for density in (0.05, 0.8):
        n, edges, _ = random_graph(40, density, seed=seed)
        _, total, _ = prim(n, edges)
        assert abs(total - kruskal_total(n, edges)) < 1e-6, (seed, density)
print("Random graphs OK: Prim matches Kruskal on 40 graphs")