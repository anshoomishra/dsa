from collections import defaultdict
import heapq

# Graph representation using adjacency list

class Graph:
    def __init__(self, edges):
        self.graph = defaultdict(list)
        for u, v, w in edges:
            self.graph[u].append((v, w))
            self.graph[v].append((u, w))  # For undirected graph

    

# Dijkstra's algorithm for finding the shortest path in a graph

def dijkstra(graph, start):
    # Initialize distances and priority queue
    distances = {node: float('infinity') for node in graph.graph}
    distances[start] = 0
    priority_queue = [(0, start)]  # (distance, node)

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Nodes can only be added once to the priority queue
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph.graph[current_node]:
            distance = current_distance + weight

            # Only consider this new path if it's better
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances