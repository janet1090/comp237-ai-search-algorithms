# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 18:14:02 2026

@author: adewu
"""

# COMP237 - Exercise 1: Classmate Search
# Student: Janet Adewusi
# State class for representing a student

from GraphData_Janet import graph


class State:
    def __init__(self, name=None):
        self.name = name
    def successorFunction(self):
        return graph[self.name]
    def checkGoalState(self, goalStudent):
        return self.name == goalStudent