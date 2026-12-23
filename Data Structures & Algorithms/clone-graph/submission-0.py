"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned = {}

        def dfs(node):
            if node in cloned:
                return cloned[node]
            copy = Node(node.val)
            cloned[node] = copy
            for n in node.neighbors:
                copy.neighbors.append(dfs(n))

            return copy


        return dfs(node) if node else None
