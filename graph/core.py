from collections import defaultdict


class Graph:
    def __init__(self):
        self._adjacency = defaultdict(set)

    def add_vertex(self, v):
        if v not in self._adjacency:
            self._adjacency[v] = set()

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self._adjacency[u].add(v)
        self._adjacency[v].add(u)

    def neighbors(self, v):
        return self._adjacency.get(v, set())
    
    def vertices(self):
        return set(self._adjacency.keys())
    
    def __repr__(self):
        return f"Graph({dict(self._adjacency)})"
    
    def bfs(self, start):
        """Parcours en largeur à partir de start. Renvoie la liste des sommets visités"""
        visited = []
        queue = []

        if start not in self._adjacency:
            return visited
        
        visited.append(start)
        queue.append(start)
        while queue:
            current = queue.pop(0)
            for neighbor in self.neighbors(current):
                if neighbor not in visited:
                    visited.append(neighbor)
                    queue.append(neighbor)
        
        return visited

