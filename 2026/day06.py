import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import math

connections = open("inputs/2026/day06.txt").read().splitlines()

G = nx.Graph()

for conn in connections:
    source, destinations = conn.split("-")
    destinations = destinations.split(",")

    G.add_node(source)

    for dest in destinations:
        G.add_node(dest)
        G.add_edge(source, dest)

print("Result 1", nx.center(G))