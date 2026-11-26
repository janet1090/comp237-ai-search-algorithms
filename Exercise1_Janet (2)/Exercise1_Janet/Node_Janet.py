# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 18:16:27 2026

@author: adewu
"""

# COMP237 - Exercise 1: Classmate Search
# Student: Janet Adewusi
# Node class based on professor's BFS example

class Node:

    def __init__(self, state):
        self.state = state
        self.depth = 0
        self.children = []
        self.parent = None

    # Add a child node to the search tree
    def addChild(self, childNode):
        self.children.append(childNode)
        childNode.parent = self
        childNode.depth = self.depth + 1

    # Display the BFS search tree
    def printTree(self):
        print(self.depth, " - ", self.state.name)
        for child in self.children:
            child.printTree()

    # Display the shortest introduction path
    def printPath(self):
        if self.parent is not None:
            self.parent.printPath()
        print("-> ", self.state.name)
