# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 17:40:27 2026

@author: adewu
"""

# COMP237 - Exercise 1: Classmate Search
# Student: Janet Adewusi
# This module stores the relationships between classmates.

graph = {}
graph["Adam"] = ["Bob", "Janet", "Ema"]
graph["Bob"] = ["Adam", "Dolly", "Ema"]
graph["Ema"] = ["Adam", "Bob", "Dolly"]
graph["Janet"] = ["Adam", "George", "Frank"]
graph["George"] = ["Janet"]
graph["Frank"] = ["Janet"]
graph["Dolly"] = ["Bob", "Ema"]
# Check that every connection works in both directions
for student in graph:
    for friend in graph[student]:
        if student not in graph[friend]:
            print("Missing reverse connection:", friend, "->", student)