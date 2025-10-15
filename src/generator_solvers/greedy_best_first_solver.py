import heapq

def greedy_best_first_generator(maze, start, goal):
    """
    Greedy Best-First Search sp uses only heuristic (distance to goal).
    Fast but may not find optimal path and creates interesting exploration patterns.
    """
    # Priority queue: (h_score, current_node)
    open_set = [(0, start)]
    visited = set()
    parent = {start: None}
    
    def heuristic(node1, node2):
        # Manhattan distance heuristic
        return abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])
    
    while open_set:
        h_score, current = heapq.heappop(open_set)
        
        if current in visited:
            continue
            
        visited.add(current)
        
        # Yield the current state for visualisation
        frontier = [node for _, node in open_set if node not in visited]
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
                
            if neighbor not in [node for _, node in open_set]:
                parent[neighbor] = current
                h_score = heuristic(neighbor, goal)
                heapq.heappush(open_set, (h_score, neighbor))
    
    # If no path found
    yield {
        "current": None,
        "visited": visited.copy(),
        "frontier": [],
        "path": None,
        "finished": True
    }