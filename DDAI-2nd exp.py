from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def bfs(self, start, goal):
        visited, queue = set(), deque([(start, [start])])

        while queue:
            current, path = queue.popleft()
            if current == goal:
                return path  # Found the path to the goal
            if current not in visited:
                visited.add(current)
                queue.extend((neighbor, path + [neighbor]) for neighbor in self.graph[current] if neighbor not in visited)

        return None  # No path found

# Define the graph
g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(1, 4)
g.add_edge(2, 5)
g.add_edge(2, 6)
g.add_edge(3, 7)

# Find the path from node 0 to node 7 using BFS
start_node, goal_node = 0, 7
path_to_goal = g.bfs(start_node, goal_node)

print(f"Path from node {start_node} to node {goal_node}:", path_to_goal if path_to_goal else f"No path found.")
