"""A small BFS implementation used by tests.

This helper performs a breadth-first search on the provided `maze` object.
"""


def bfs_solver(maze, start, end):
    # Track visited cells to avoid revisiting and infinite loops
    visited = [[False for _ in range(maze.cols)] for _ in range(maze.rows)]
    visited[start[0]][start[1]] = True
    queue = []
    queue.append(start)
    parent = {} 
    parent[start] = None
    
    while len(queue) != 0:
        u = queue.pop(0)  
        if u == end:
            # Reconstruct path
            path = []
            current = end
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path
        
        # Get all valid neighbors (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            nr, nc = u[0] + dr, u[1] + dc
            
            # Check bounds and if it's a valid path
            if (0 <= nr < maze.rows and 0 <= nc < maze.cols and 
                not visited[nr][nc] and maze.is_valid_move((nr, nc))):
                
                visited[nr][nc] = True
                neighbor = (nr, nc)
                queue.append(neighbor)
                parent[neighbor] = u
    
    return None
