def bfs_solver_generator(maze, start, goal):
    from collections import deque
    queue = deque([start])
    visited = set([start])
    parent = {start: None}
    while queue:
        current = queue.popleft()
        # Yield the current state for visualisation
        yield {
            "current": current,
            "visited": visited.copy(),
            "frontier": list(queue),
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
                "frontier": list(queue),
                "path": path,
                "finished": True
            }
            return
        for neighbor in maze.get_neighbours(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
    # If no path found
    yield {
        "current": None,
        "visited": visited.copy(),
        "frontier": list(queue),
        "path": None,
        "finished": True
    }