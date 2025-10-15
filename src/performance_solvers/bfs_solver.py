"""BFS Maze Solver"""
import time
from collections import deque


def bfs_solve(maze):
    """Solves the maze using BFS algorithm and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    queue = deque([start])
    visited = {start}
    
    while queue:
        current = queue.popleft()
        
        if current == goal:
            return time.perf_counter() - start_time
        
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return time.perf_counter() - start_time