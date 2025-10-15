import heapq

def astar_solver_generator(maze, start, goal):
    # Priority queue: (f_score, g_score, current_node)
    open_set = [(0, 0, start)]
    visited = set()
    parent = {start: None}
    g_score = {start: 0}
    
    def heuristic(node1, node2):
        # Manhattan distance heuristic
        return abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])
    
    while open_set:
        f_score, g_score_current, current = heapq.heappop(open_set)
        
        if current in visited:
            continue
            
        visited.add(current)
        
        # Yield the current state for visualisation
        frontier = [node for _, _, node in open_set if node not in visited]
        yield {
            "current": current,
            "visited": visited.copy(),
            "frontier": frontier,
            "parent": parent.copy()
        }
        
        if current == goal:
            # Reconstruct path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            path.reverse()
            yield {
                "current": goal,
                "visited": visited.copy(),
                "frontier": frontier,
                "path": path,
                "finished": True
            }
            return
            
        for neighbor in maze.get_neighbours(current):
            if neighbor in visited:
                continue
                
            tentative_g_score = g_score[current] + 1  # Assuming unit cost for each step
            
            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                parent[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score, tentative_g_score, neighbor))
    
    # If no path found
    yield {
        "current": None,
        "visited": visited.copy(),
        "frontier": [],
        "path": None,
        "finished": True
    }
