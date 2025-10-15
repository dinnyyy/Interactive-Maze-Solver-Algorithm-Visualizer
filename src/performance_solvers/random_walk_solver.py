"""Random Walk with Backtrack Maze Solver"""
import time
import random


def random_walk_with_backtrack_solve(maze, max_steps=10000):
    """Solves the maze using Random Walk with Backtracking and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    current = start
    visited = set()
    recent_visits = {}  # Track when cells were last visited
    steps = 0
    
    while current != goal and steps < max_steps:
        visited.add(current)
        recent_visits[current] = steps
        steps += 1
        
        # Get all available neighbors
        all_neighbors = list(maze.get_neighbours(current))
        
        # Prefer unvisited neighbors, then least recently visited
        unvisited = [n for n in all_neighbors if n not in visited]
        if unvisited:
            candidates = unvisited
        else:
            # Choose least recently visited
            candidates = sorted(all_neighbors, key=lambda n: recent_visits.get(n, -1))
        
        if not candidates:
            break
        
        # Add some randomness but bias toward better choices
        if len(candidates) > 1 and random.random() < 0.7:
            # 70% chance to pick from best half of candidates
            best_half = candidates[:max(1, len(candidates)//2)]
            next_pos = random.choice(best_half)
        else:
            next_pos = random.choice(candidates)
        
        current = next_pos
    
    return time.perf_counter() - start_time