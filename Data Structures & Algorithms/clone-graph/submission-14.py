"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

"""
[[2, 4],[1,3],[2],[1]]

node 1 (first node):
val = 1 , neighbor = 1: [2,4]

node 2
val = 2, neightbor = 2: [1,3]

node 3
val = 3, neighbor = [2]

node 4
val = 
"""
from collections import defaultdict
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        OldtoNew = {}

        def dfs(node):
            if not node:
                return 
            if node in OldtoNew:
                return OldtoNew[node] # 
            
            copy = Node(node.val) # 
            OldtoNew[node] = copy

            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            
            return OldtoNew[node]

        return dfs(node) if node else None
        
# what node should I output, 




        def dfs(node):
            if not node:
                return
            if node in OldtoNew:
                return
            # what dfs should do?
            copy = Node(node.val)
            OldtoNew[node] = copy

            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            
            return copy
        
        return dfs(node) if node else None
            