import networkx as nx
import matplotlib.pyplot as plt

def partOne(inp):
    grid = makeGrid(inp)
    return nx.center(grid)

def makeGrid(inp):
    grid = nx.Graph()
    for l in inp:
        light = l.strip().split("-")
        lhs = light[0]
        rhs = light[1].split(",")
        for r in rhs:
            grid.add_edge(lhs, r)
    return grid

def partTwo(inp):
    grid = makeGrid(inp)
    pos = nx.nx_agraph.graphviz_layout(grid)
    colours = ["red" if node in ["1", "2", "3", "2026"] else "skyblue" for node in grid]
    labels = {"1": "1", "2": "2", "3": "3", "2026": "2026"}
    nx.draw(grid, pos, node_color=colours, with_labels=False)
    nx.draw_networkx_labels(grid, pos=pos, font_size=6, labels=labels)
    plt.show()
    return 0

with open('input.txt') as f:
    file_input = f.readlines()

print("Part One", partOne(file_input))
print("Part Two:", partTwo(file_input))