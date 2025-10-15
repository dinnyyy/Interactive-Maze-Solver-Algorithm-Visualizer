"""Greedy Best-First Maze Solver"""
import heapq
import time


def greedy_best_first_solve(maze):
    """Solves the maze using Greedy BestFirst Search and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    # Manhattan distance heuristic
    def heuristic(pos):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])
    
    # Priority queue: (h_score, counter, position)
    counter = 0
    open_set = [(heuristic(start), counter, start)]
    visited = set()
    
    while open_set:
        h_score, _, current = heapq.heappop(open_set)
        
        if current in visited:
            continue
        
        visited.add(current)
        
        if current == goal:
            return time.perf_counter() - start_time
        
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                counter += 1
                h = heuristic(neighbor)
                heapq.heappush(open_set, (h, counter, neighbor))
    
    return time.perf_counter() - start_time