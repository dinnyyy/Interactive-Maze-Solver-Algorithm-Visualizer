"""Generator for maze"""
import random


def generate_prims(maze):
    """This function generates the maze using Prim's algorithm"""
    rows, cols = maze.rows, maze.cols
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    walls = []  
    
    def add_walls(r, c):
        """Add walls around a cell to the walls list"""
        directions = [(0, 2), (0, -2), (2, 0), (-2, 0)] 
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                wall_r, wall_c = r + dr//2, c + dc//2
                walls.append((nr, nc, wall_r, wall_c))
    
    def carve_path(start_r, start_c):
        """Start Prim's algorithm from the given cell"""
        # Mark starting cell as visited and add it to the maze
        visited[start_r][start_c] = True
        maze.set_path((start_r, start_c))
        
        # Add walls around the starting cell
        add_walls(start_r, start_c)
        
        # Continue until all walls are processed
        while walls:
            # Pick a random wall from the list
            wall_idx = random.randint(0, len(walls) - 1)
            nr, nc, wall_r, wall_c = walls.pop(wall_idx)
            
            # If the cell hasn't been visited yet
            if not visited[nr][nc]:
                # Mark the new cell as visited
                visited[nr][nc] = True
            
                maze.set_path((wall_r, wall_c)) 
                maze.set_path((nr, nc))         
                
                add_walls(nr, nc)
    
    # Start from the exit point
    sr, sc = maze.get_entrance()
    carve_path(sr, sc)
    
    # Make sure exit is clear
    maze.set_path(maze.get_exit())
    return maze