from make_input import load_ghana_pipeline
from prim import prim
from visualize import animate_prim

n, edges, positions = load_ghana_pipeline()
names = list("ABCDEFGHIJ")
mst_edges, total, steps = prim(n, edges)
print(total)   # should print 1590.0
anim = animate_prim(n, edges, positions, steps, labels=names, save_as="prim.gif")