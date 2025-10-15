
"""DFS Maze Solver"""
import time


def dfs_solve(maze):
    """Solves the maze using DFS algorithm and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    stack = [start]
    visited = {start}
    
    while stack:
        current = stack.pop()
        
        if current == goal:
            return time.perf_counter() - start_time
        
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    
    return time.perf_counter() - start_time