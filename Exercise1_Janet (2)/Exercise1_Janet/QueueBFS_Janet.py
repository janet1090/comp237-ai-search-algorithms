# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 18:20:10 2026

@author: adewu
"""


# COMP237 - Exercise 1: Classmate Search
# Student: Janet Adewusi
# Breadth-First Search (BFS)
# Based on the professor's BFS class example

from collections import deque
from GraphData_Janet import graph
from State_Janet import State
from Node_Janet import Node


# Function to find the shortest introduction path
def BFS_Janet(graph_name=None, start_student=None, end_student=None):

    # Check if all arguments are provided
    if not graph_name or not start_student or not end_student:
        print("Sorry, please provide all three arguments.")
        return

    # Check whether the graph name is correct
    if graph_name != "GraphX":
        print("Sorry, the graph name is not valid.")
        return

    # Check whether both students exist in the graph
    if start_student not in graph or end_student not in graph:
        print("Sorry, one or both students are not in the graph.")
        return

    # Create a FIFO queue for BFS
    queue = deque([])

    # Keep track of students already visited
    visited = []

    # Create the starting state and root node
    initialState = State(start_student)
    root = Node(initialState)

    # Add the starting student to the queue
    queue.append(root)
    visited.append(root.state.name)

    # Continue searching while the queue is not empty
    while len(queue) > 0:

        # Remove the first student from the queue (FIFO)
        currentNode = queue.popleft()

        print("-- dequeue --", currentNode.state.name)

        # Check whether we have reached the destination
        if currentNode.state.checkGoalState(end_student):
            print("Reached goal state!")
            print("----------------------")
            print("Shortest Introduction Path:")
            currentNode.printPath()
            break

        # Find students connected to the current student
        childStates = currentNode.state.successorFunction()

        # Explore each connected student
        for childState in childStates:
            childNode = Node(State(childState))

            # Avoid visiting the same student twice
            if childNode.state.name not in visited:
                visited.append(childNode.state.name)
                currentNode.addChild(childNode)
                queue.append(childNode)

    else:
        # This runs if the queue becomes empty without finding the goal
        print("Sorry, no introduction path was found.")

    # Display the BFS search tree
    print("----------------------")
    print("BFS Search Tree:")
    root.printTree()

    # Display the students discovered during the search
    print("----------------------")
    print("Visited Students:", visited)


# COMP237 - Exercise 1
# Required BFS Test Cases

print("========== TEST 1: DOLLY TO JANET ==========")
BFS_Janet("GraphX", "Dolly", "Janet")

print("\n========== TEST 2: GEORGE TO BOB ==========")
BFS_Janet("GraphX", "George", "Bob")

print("\n========== TEST 3: INVALID STUDENT ==========")
BFS_Janet("GraphX", "Dolly", "Michael")
print("\n========== TEST 4: MISSING ARGUMENT ==========")
BFS_Janet("GraphX", "Dolly", "")
print("\n========== TEST 5: INVALID GRAPH NAME ==========")
BFS_Janet("WrongGraph", "Dolly", "Janet")
print("\n========== TEST 6: OMITTED ARGUMENT ==========")
BFS_Janet("GraphX", "Dolly")
print("\n========== TEST 7: NO RELATIONSHIP ==========")

# Temporarily add a student with no connections
graph["Michael"] = []

# Search for a path that does not exist
BFS_Janet("GraphX", "Dolly", "Michael")

# Remove the temporary student
del graph["Michael"]