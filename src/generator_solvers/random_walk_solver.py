import random

def random_walk_generator(maze, start, goal, max_steps=10000):
    """
    Random walk algorithm so randomly chooses available neighbors.
    Not efficient but interesting to visualize.
    """
    current = start
    visited = set()
    path = [start]
    steps = 0
    
    while current != goal and steps < max_steps:
        visited.add(current)
        steps += 1
        
        # Get all available neighbors
        neighbors = list(maze.get_neighbours(current))
        
        # Yield current state
        yield {
            "current": current,
            "visited": visited.copy(),
            "frontier": neighbors,  # Show available options
            "path": path.copy(),
            "parent": {}
        }
        
        if not neighbors:
            # Dead end but this shouldn't happen in a proper maze
            break
            
        # Randomly choose next direction
        next_pos = random.choice(neighbors)
        current = next_pos
        path.append(current)
    
    # Final yield
    visited.add(current)
    final_path = path.copy() if current == goal else None
    
    yield {
        "current": current,
        "visited": visited.copy(),
        "frontier": [],
        "path": final_path,
        "finished": True
    }

def random_walk_with_backtrack_generator(maze, start, goal, max_steps=10000):
    """
    Random walk with simple backtracking so avoids recently visited cells.
    Slightly more intelligent than pure random walk.
    """
    current = start
    visited = set()
    path = [start]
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
        
        # Yield current state
        yield {
            "current": current,
            "visited": visited.copy(),
            "frontier": candidates,
            "path": path.copy(),
            "parent": {}
        }
        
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
        path.append(current)
    
    # Final yield
    visited.add(current)
    final_path = path.copy() if current == goal else None
    
    yield {
        "current": current,
        "visited": visited.copy(),
        "frontier": [],
        "path": final_path,
        "finished": True
    }