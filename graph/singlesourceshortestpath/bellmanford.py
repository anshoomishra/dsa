# Bellman ford algorithm for finding the shortest path in a graph with negative weights
from collections import defaultdict

class Graph:
    def __init__(self, edges):
        self.graph = edges
        self.vertices = set()
        for u, v, w in edges:
            self.vertices.add(u)
            self.vertices.add(v)

    def bellman_ford(self, start):
        # Initialize distances
        distances = {vertex: float('infinity') for vertex in self.vertices}
        distances[start] = 0

        # Relax edges |V| - 1 times
        for _ in range(len(self.vertices) - 1):
            for u, v, w in self.graph:
                if distances[u] != float('infinity') and distances[u] + w < distances[v]:
                    distances[v] = distances[u] + w

        # Check for negative weight cycles
        for u, v, w in self.graph:
            if distances[u] != float('infinity') and distances[u] + w < distances[v]:
                raise ValueError("Graph contains a negative weight cycle")

        return distances