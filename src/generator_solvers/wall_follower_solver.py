def wall_follower_generator(maze, start, goal, hand='right'):
    """
    Wall follower algorithm using right-hand rule (or left-hand rule).
    """
    # Direction vectors: North, East, South, West
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    direction_names = ['N', 'E', 'S', 'W']
    
    current = start
    # Start facing a direction where we can move
    current_dir = 0  # Start facing North
    
    # Find initial direction
    for i, direction in enumerate(directions):
        next_pos = (current[0] + direction[0], current[1] + direction[1])
        if next_pos in maze.get_neighbours(current):
            current_dir = i
            break
    
    visited = set()
    path = [start]
    
    while current != goal:
        visited.add(current)
        
        # Yield current state
        yield {
            "current": current,
            "visited": visited.copy(),
            "frontier": [],  # Wall follower doesn't maintain a frontier
            "path": path.copy(),
            "parent": {}
        }
        
        # Try to turn right (or left) and move
        if hand == 'right':
            # Try right then forward then left then back
            turn_order = [1, 0, -1, 2]  # Relative to current direction
        else:  # left hand
            # Try left then forward then right then back
            turn_order = [-1, 0, 1, 2]  # Relative to current direction
        
        moved = False
        for turn in turn_order:
            new_dir = (current_dir + turn) % 4
            direction = directions[new_dir]
            next_pos = (current[0] + direction[0], current[1] + direction[1])
            
            # Check if we can move in this direction
            if next_pos in maze.get_neighbours(current):
                current = next_pos
                current_dir = new_dir
                path.append(current)
                moved = True
                break
        
        if not moved:
            # This shouldn't happen in a proper maze but handle it
            break
            
        # Safety check to prevent infinite loops
        if len(path) > maze.rows * maze.cols * 2:
            break
    
    # Final yield when goal is reached
    visited.add(current)
    yield {
        "current": current,
        "visited": visited.copy(),
        "frontier": [],
        "path": path.copy(),
        "finished": True
    }