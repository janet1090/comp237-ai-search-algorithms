# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 22:06:34 2026

@author: adewu
"""


# COMP237 - Exercise 1: Classmate Search
# Student: Janet Adewusi
# Visualize the classmate relationships

import networkx as nx
import matplotlib.pyplot as plt
from GraphData_Janet import graph

# Create an undirected graph
G = nx.Graph()

# Add students and their connections
for student, friends in graph.items():
    G.add_node(student)

    for friend in friends:
        G.add_edge(student, friend)

# Arrange students similarly to the professor's diagram
positions = {
    "Adam": (0, 3),
    "Ema": (-2, 1.5),
    "Janet": (0, 1.5),
    "Bob": (2, 1.5),
    "George": (-1.5, 0),
    "Frank": (0, 0),
    "Dolly": (2.5, 0)
}

# Draw the graph
plt.figure(figsize=(10, 6))

nx.draw(
    G,
    pos=positions,
    with_labels=True,
    node_color="lightblue",
    node_size=2400,
    font_size=12,
    font_weight="bold",
    edge_color="black",
    width=2
)

plt.title("COMP237 - Classmate Graph (Janet)")
plt.axis("off")
plt.show()
