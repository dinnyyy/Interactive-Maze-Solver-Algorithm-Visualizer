"""Wall Follower Maze Solver"""
import time


def wall_follower_solve(maze, hand='right'):
    """Solves the maze using Wall Follower algorithm and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    
    current = start
    
    # Find initial direction 
    current_dir = 1  # Start facing East
    for i, direction in enumerate(directions):
        next_pos = (current[0] + direction[0], current[1] + direction[1])
        if maze.is_valid_move(next_pos):
            current_dir = i
            break
    
    visited_with_direction = set()  
    steps = 0
    max_steps = maze.rows * maze.cols * 4  
    
    while current != goal and steps < max_steps:
        state = (current, current_dir)
        
        # If we've been in this state before we're in a loop 
        if state in visited_with_direction:
            break
        
        visited_with_direction.add(state)
        
        # Right-hand rule: try right, then forward, then left, then back
        if hand == 'right':
            tries = [1, 0, -1, 2]  # right, forward, left, back (relative turns)
        else:
            tries = [-1, 0, 1, 2]  # left, forward, right, back
        
        moved = False
        for turn in tries:
            new_dir = (current_dir + turn) % 4
            direction = directions[new_dir]
            next_pos = (current[0] + direction[0], current[1] + direction[1])
            
            if maze.is_valid_move(next_pos):
                current = next_pos
                current_dir = new_dir
                moved = True
                break
        
        if not moved:
            break
        
        steps += 1
    
    # If wall following failed or took too long, fall back to BFS
    if current != goal:
        from collections import deque
        queue = deque([start])
        visited = {start}
        
        while queue:
            current = queue.popleft()
            
            if current == goal:
                break
            
            for neighbor in maze.get_neighbours(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
    
    return time.perf_counter() - start_time