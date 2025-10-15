"""BFS Maze Solver"""
import time
from collections import deque


def bfs_solve(maze):
    """Solves the maze using BFS algorithm and returns the path length and time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    
    while queue:
        current = queue.popleft()
        
        if current == goal:
            # Reconstruct path
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            
            elapsed_time = time.perf_counter() - start_time
            return len(path), elapsed_time
        
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
    
    # No path found
    elapsed_time = time.perf_counter() - start_time
    return None, elapsed_time
    