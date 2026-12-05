from make_input import load_ghana_pipeline , random_graph
from prim import prim
from visualize import animate_prim

n, edges, positions = load_ghana_pipeline()
names = list("ABCDEFGHIJ")
mst_edges, total, steps = prim(n, edges)
print(total)   # should print 1590.0
anim = animate_prim(n, edges, positions, steps, labels=names, save_as="prim.gif")


n, edges, positions = random_graph(20, .05, seed=None, size=100.0)
name = list("ABCEDFGHIJKLONOPQRST")
mst_edges, total, steps = prim(n,edges)
anim = animate_prim(n, edges, positions, steps, labels=name, save_as="prim1.gif")