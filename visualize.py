"""
visualize.py (Breanne Blubaugh)
Input (from make_input.py):
    n   = number of vertices, labeled 0...n-1
    edges = [(u,v, weight), ....]
    positions [(x,y)....] one per vertex
Output (from prim.py):
    steps = [("add edge", u,v,w),....] in the order prim adds them


"""
import matplotlib.pyplot as plt
import matplotlib.animation import FuncAnimation

def draw_graph(ax, n, edges, positions, tree_edges=(), current=None, labels=None):
    """Draw the whole graph. Tree edges are thick/red, the newest one is green."""
    ax.clear();
    tree