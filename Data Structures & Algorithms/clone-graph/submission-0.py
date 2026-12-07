"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        adjList = {}
        queue = deque()
        seen = set()

        if not node: return None
        
        queue.append(node)
        
        adjList[node.val] = []

        while queue:
            for i in range(len(queue)):
                selected_node = queue.popleft()
                if selected_node in seen:
                    continue
                if selected_node not in seen:
                    adjList[selected_node.val] = []
                for node in selected_node.neighbors:
                    adjList[selected_node.val].append(node.val)
                    queue.append(node)

                
                seen.add(selected_node)
        
        clones = {}
                
        for key in adjList:
            clones[key] = Node(key)

        for key in clones:
            for val in adjList[key]:
                clones[key].neighbors.append(clones[val])
        
        if clones:
            return clones[1]
        else: return None



        