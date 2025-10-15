"""A* Maze Solver"""
import heapq
import time


def astar_solve(maze):
    """Solves the maze using A* algorithm and returns the time taken in seconds"""
    start_time = time.perf_counter()
    
    start = maze.get_entrance()
    goal = maze.get_exit()
    
    # Manhattan distance heuristic
    def heuristic(pos):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])
    
    # Priority queue: (f_score, counter, position)
    counter = 0
    open_set = [(heuristic(start), counter, start)]
    open_set_dict = {start: heuristic(start)}  # Track what's in open set
    
    g_scores = {start: 0}
    closed_set = set()
    
    while open_set:
        f_score, _, current = heapq.heappop(open_set)
        
        # Remove from open set tracking
        if current in open_set_dict:
            del open_set_dict[current]
        
        if current in closed_set:
            continue
        
        closed_set.add(current)
        
        if current == goal:
            return time.perf_counter() - start_time
        
        current_g = g_scores[current]
        
        for neighbor in maze.get_neighbours(current):
            if neighbor in closed_set:
                continue
            
            tentative_g = current_g + 1
            
            if neighbor in g_scores and tentative_g >= g_scores[neighbor]:
                continue
            
            g_scores[neighbor] = tentative_g
            f = tentative_g + heuristic(neighbor)
            
            if neighbor not in open_set_dict or f < open_set_dict[neighbor]:
                counter += 1
                heapq.heappush(open_set, (f, counter, neighbor))
                open_set_dict[neighbor] = f
    
    return time.perf_counter() - start_time