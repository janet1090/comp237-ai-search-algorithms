'''
@author: Devangini Patel
'''
from State import State
from Node import Node
import queue
from TreePlot import TreePlot
    

def performUCSSearch():
    """
    This method performs Uniform Cost Search (UCS)
    """
    
    #create queue
    pqueue = queue.PriorityQueue()
    
    #create root node
    initialState = State()
    root = Node(initialState, None)
    
    #show the search tree explored so far
    treeplot = TreePlot()
    treeplot.generateDiagram(root, root)
    
    #add to priority queue
    pqueue.put((root.costFromRoot, root))
    # Count the number of nodes expanded
    nodesExpanded = 0
    # Keep track of the cheapest cost used to expand each location
    explored = {}
    #check if there is something in priority queue to dequeue
    while not pqueue.empty(): 
        
        #dequeue nodes from the priority Queue
        _, currentNode = pqueue.get()
        
        #remove from the fringe
        currentNode.fringe = False
        # Get the current location and its travel cost
        currentPlace = currentNode.state.place
        currentCost = currentNode.costFromRoot

        # Skip locations already expanded at a cheaper or equal cost
        if currentPlace in explored and explored[currentPlace] <= currentCost:
            continue

        # Record the cheapest expansion cost
        explored[currentPlace] = currentCost
        #check if it has goal State
        print ("-- dequeue --", currentNode.state.place)
        
        #check if this is goal state
        if currentNode.state.checkGoalState():
            print ("reached goal state")
            #print the path
            print ("----------------------")
            print ("Path")
            currentNode.printPath()
            
            #show the search tree explored so far
            treeplot = TreePlot()
            treeplot.generateDiagram(root, currentNode)
            break
            
        # Count this node because we are expanding its children
        nodesExpanded += 1
        # Get the child nodes
        childStates = currentNode.state.successorFunction()
       
        for childState in childStates:
            
            childNode = Node(State(childState), currentNode)
            
            #add to tree and queue
            pqueue.put((childNode.costFromRoot, childNode))
            
        #show the search tree explored so far
        treeplot = TreePlot()
        treeplot.generateDiagram(root, currentNode)
        
                
    #print tree
    print ("----------------------")
    print ("Tree")
    root.printTree()
    print("----------------------")
    print("Number of nodes expanded:", nodesExpanded)
    print("Goal depth (levels from start):", currentNode.depth)
    print("Total path cost:", currentNode.costFromRoot)
performUCSSearch()