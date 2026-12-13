import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import math

connections = open("inputs/2026/day06.txt").read().splitlines()

def remove_outer_edges(F) -> str:
    F = F.copy()
    while len(F.nodes) > 1:
        remove_nodes = [node for node,degree in dict(F.degree()).items() if degree < 4]

        F.remove_nodes_from(remove_nodes)

    return F.nodes

G = nx.Graph()

for conn in connections:
    source, destinations = conn.split("-")
    destinations = destinations.split(",")

    G.add_node(source)

    for dest in destinations:
        G.add_node(dest)
        G.add_edge(source, dest)

# lazy
# print("Result 1:", nx.center(G)[0])

# seld-made

print("Result 1:", remove_outer_edges(G))

id1 = (47, 30)
id2 = (29, 59)
id3 = (56, 35)

#test
id1 = (11, 20)
id2 = (10,22)
id3 = (12, 20)

# identify corners
corners = [node for node,degree in dict(G.degree()).items() if degree == 2]

grid = {}
starting_corner = corners[0]
grid[starting_corner] = (1, 1)

path_1 = nx.dijkstra_path(G, starting_corner, "1")

degrees = dict(G.degree())


color_map = ['yellow' if node in ['1', '2', '3', '2026'] else 'blue' for node in G]
pos = nx.nx_agraph.graphviz_layout(G,prog='neato', args ='')

nx.draw_networkx(G, pos,font_size=12, node_color=color_map)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels,label_pos=0.5, font_size=12)
plt.margins(0.1,0.1)
plt.show()
# part 2 by.. looking and counting