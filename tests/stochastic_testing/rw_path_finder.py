"""Random Walk with Backtrack Maze Solver"""
import time
import random


def random_walk_with_backtrack_solve(maze, base_max_steps=50000):
    """Solves the maze using Random Walk with Backtracking and returns the path length and time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    # Scale max steps based on maze size to ensure larger mazes have enough attempts
    maze_size = maze.rows * maze.cols
    max_steps = max(base_max_steps, maze_size * 10)
    
    current = start
    path = [start]
    visited_count = {} 
    steps = 0
    
    while current != goal and steps < max_steps:
        steps += 1
        visited_count[current] = visited_count.get(current, 0) + 1
        
        # Get all available neighbors
        all_neighbors = list(maze.get_neighbours(current))
        
        if not all_neighbors:
            if len(path) > 1:
                path.pop()
                current = path[-1]
            continue
        
        # Prioritize unvisited or less visited neighbors
        neighbor_scores = []
        for neighbor in all_neighbors:
            visit_count = visited_count.get(neighbor, 0)
            # Score: lower visit count = higher priority (negative for sorting)
            score = -visit_count
            neighbor_scores.append((score, neighbor))
        
        # Sort by score (best first) and add some randomness
        neighbor_scores.sort(reverse=True)
        
        # Choose from top candidates with some randomness
        if len(neighbor_scores) > 1 and random.random() < 0.8:
            # 80% chance to pick from best half
            best_half_count = max(1, len(neighbor_scores) // 2)
            candidates = [n for _, n in neighbor_scores[:best_half_count]]
        else:
            candidates = [n for _, n in neighbor_scores]
        
        next_pos = random.choice(candidates)
        
        if next_pos in path[-10:] and len(path) > 5 and random.random() < 0.3:
            # 30% chance to backtrack instead of revisiting recent positions
            if len(path) > 1:
                path.pop()
                current = path[-1]
            continue
        
        current = next_pos
        path.append(current)
    
    elapsed_time = time.perf_counter() - start_time
    
    if current == goal:
        return len(path), elapsed_time
    else:
        return _fallback_dfs_solve(maze, start, goal, start_time)


def _fallback_dfs_solve(maze, start, goal, start_time):
    """Fallback DFS solver to guarantee finding a path if one exists"""
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        current, path = stack.pop()
        
        if current == goal:
            elapsed_time = time.perf_counter() - start_time
            return len(path), elapsed_time
        
        if current in visited:
            continue
            
        visited.add(current)
        
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
    
    elapsed_time = time.perf_counter() - start_time
    return None, elapsed_time