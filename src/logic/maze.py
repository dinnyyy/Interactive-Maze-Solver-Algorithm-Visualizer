"""Maze module"""


class Maze:
    """Class Maze"""
    def __init__(self, rows, cols):
        """Initialises"""
        self.rows = rows
        self.cols = cols

        self.grid = [[True for _ in range(cols)] for _ in range(rows)]
        self.entrance = (0, 0)
        self.exit = (rows-1, cols-1)

    def is_in_bounds(self, pos):
        """Checks if position is inbounds"""
        r, c = pos
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_wall(self, pos):
        """Checks if there is a wall at a position"""
        r, c = pos
        return self.grid[r][c]

    def set_path(self, pos):
        """Sets a block for a path"""
        r, c = pos
        self.grid[r][c] = False

    def is_valid_move(self, pos):
        """Checks if the move is valid"""
        return self.is_in_bounds(pos) and not self.is_wall(pos)

    def get_entrance(self):
        """Returns the entrance"""
        return self.entrance

    def get_exit(self):
        """Returns the exit"""
        return self.exit

    def get_neighbours(self, pos):
        """Returns valid neighbouring positions (up, down, left, right) that are not walls"""
        r, c = pos
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
        neighbours = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            neighbour = (nr, nc)
            if self.is_valid_move(neighbour):
                neighbours.append(neighbour)
        return neighbours
