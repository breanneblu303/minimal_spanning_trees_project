"""
visualize.py (Breanne Blubaugh)
Input (from make_input.py):
    n   = number of vertices, labeled 0...n-1
    edges = [(u,v, weight), ....]
    positions [(x,y)....] one per vertex
Output (from prim.py):
    steps = [("add edge", u,v,w),....] in the order prim adds them


"""
# matplotlib is the plotting library. pyplot is its simple drawing interface.
import matplotlib.pyplot as plt
# FuncAnimation calls a function over and over to make an animation.
from matplotlib.animation import FuncAnimation


def draw_graph(ax, n, edges, positions, tree_edges=(), current=None, labels=None):
    """Draw ONE picture of the graph (one frame of the animation).

    ax         : the drawing area (matplotlib "axes") to draw on
    n          : number of vertices (not used in the body, kept for the
                 agreed interface)
    edges      : all edges of the graph, as (u, v, weight)
    positions  : (x, y) location of each vertex
    tree_edges : edges already added to the spanning tree (drawn in red)
    current    : the edge added in this step (drawn in green), or None
    labels     : optional names for vertices (e.g. "A", "B"); default 0, 1, 2...
    """
    # Erase the previous frame so we can redraw from scratch.
    ax.clear()

    # Make a set of the tree edges for fast lookup. frozenset((u, v)) means
    # the edge 0-1 and the edge 1-0 count as the same edge, since the graph
    # is undirected.
    tree = {frozenset((u, v)) for u, v, _ in tree_edges}

    # --- Draw every edge of the graph ---
    for u, v, w in edges:
        # Look up where the two endpoints are located.
        (x1, y1), (x2, y2) = positions[u], positions[v]
        in_tree = frozenset((u, v)) in tree
        # Tree edges are thick and red; the rest are thin and light gray.
        # zorder controls layering: higher numbers are drawn on top.
        ax.plot([x1, x2], [y1, y2],
                color="red" if in_tree else "lightgray",
                linewidth=3 if in_tree else 1, zorder=1)
        # Write the weight at the middle of the edge.
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), fontsize=7,
                color="black" if in_tree else "gray", zorder=3)

    # --- Highlight the newest edge in green, on top of the red one ---
    if current:
        u, v, _ = current
        (x1, y1), (x2, y2) = positions[u], positions[v]
        ax.plot([x1, x2], [y1, y2], color="limegreen", linewidth=5, zorder=2)

    # --- Draw the vertices ---
    # Collect every vertex that touches a tree edge; those are "in the tree".
    in_tree_vertices = {x for u, v, _ in tree_edges for x in (u, v)}
    for i, (x, y) in enumerate(positions):
        # Gold circle if the vertex is in the tree, white if not yet reached.
        ax.scatter(x, y, s=300, zorder=4,
                   color="gold" if i in in_tree_vertices else "white",
                   edgecolors="black")
        # Put the vertex name in the middle of its circle.
        ax.text(x, y, labels[i] if labels else str(i),
                ha="center", va="center", fontsize=9, zorder=5)

    # Equal scaling on both axes so the map is not stretched; hide the axes.
    ax.set_aspect("equal")
    ax.axis("off")


def animate_prim(n, edges, positions, steps, labels=None, interval=1000, save_as=None):
    """Replay the step log as an animation: one frame per edge added.

    steps    : the log from prim.py
    interval : milliseconds between frames (1000 = one second)
    save_as  : filename like "prim.gif" to save instead of opening a window
    """
    # Create the window (figure) and the drawing area (ax).
    fig, ax = plt.subplots(figsize=(7, 7))

    # Keep only the "add_edge" steps and drop the label, so each item is
    # (u, v, w). s[1:] means "everything after the first element".
    added = [s[1:] for s in steps if s[0] == "add_edge"]

    def update(frame):
        """Called once per frame. frame = 0, 1, 2, ..., len(added)."""
        # Frame 0 shows the empty tree; frame k shows the first k edges.
        tree = added[:frame]
        # The newest edge is the last one in the tree so far (none at frame 0).
        current = tree[-1] if tree else None
        draw_graph(ax, n, edges, positions, tree, current, labels)
        # Title shows the step number and the running total weight.
        ax.set_title(f"Prim's algorithm: step {frame}/{len(added)}   "
                     f"total weight = {sum(w for _, _, w in tree)}")

    # frames = len(added) + 1 so we also get the starting frame with no edges.
    # repeat=False stops after the last step instead of looping.
    anim = FuncAnimation(fig, update, frames=len(added) + 1,
                         interval=interval, repeat=False)
    if save_as:
        anim.save(save_as, writer="pillow")   # needs: pip install pillow
    else:
        plt.show()                            # open the window
    # Return the animation object. matplotlib deletes animations that are
    # not stored in a variable, so the caller should keep this.
    return anim


def plot_runtimes(sizes, times_by_name, title="Running time of Prim's algorithm"):
    """Line plot of running time vs. graph size.

    sizes         : list of graph sizes, e.g. [100, 200, 400, 800]
    times_by_name : one list of times per algorithm, same length as sizes, e.g.
                    {"matrix": [0.01, 0.04, ...], "heap": [0.005, 0.01, ...]}
    """
    fig, ax = plt.subplots()
    # One line per algorithm; marker="o" puts a dot at each measurement.
    for name, times in times_by_name.items():
        ax.plot(sizes, times, marker="o", label=name)
    ax.set_xlabel("number of vertices")
    ax.set_ylabel("time (seconds)")
    ax.set_title(title)
    ax.legend()   # show which line is which algorithm
    plt.show()


# ---------------- fake data for testing (Ghana network) ----------------
# Everything below only runs when you type "python visualize.py".
# It does not run when another file does "from visualize import ...".
if __name__ == "__main__":
    # Vertex 0 = A = Takoradi, 1 = B = Cape Coast, 2 = C = Accra, and so on.
    names = list("ABCDEFGHIJ")
    n = 10

    # Every road in the paper's distance matrix, as (u, v, km). A-F is 305
    # (the paper's matrix also shows 105 once, which is a typo).
    edges = [(0,1,84),(0,5,305),(0,6,436),(1,2,145),(1,5,222),(2,3,166),
             (2,4,85),(2,5,272),(3,4,135),(3,5,336),(3,8,504),(3,9,567),
             (4,5,200),(5,6,130),(5,8,382),(6,7,375),(7,8,314),(7,9,275),(8,9,161)]

    # Rough pixel coordinates read off Figure 2 of the paper.
    # y is negated because pictures count y downward but plots count it upward.
    raw = [(307,577),(391,577),(521,561),(634,497),(536,484),
           (410,418),(306,355),(364,179),(548,240),(585,145)]
    positions = [(x, -y) for x, y in raw]

    # Hand-typed step log: the order Prim picks edges starting from vertex 0.
    # Replace this with the real output of prim.py when it is ready.
    steps = [("add_edge",0,1,84),("add_edge",1,2,145),("add_edge",2,4,85),
             ("add_edge",4,3,135),("add_edge",4,5,200),("add_edge",5,6,130),
             ("add_edge",6,7,375),("add_edge",7,9,275),("add_edge",9,8,161)]

    anim = animate_prim(n, edges, positions, steps, labels=names, save_as="prim.gif")
