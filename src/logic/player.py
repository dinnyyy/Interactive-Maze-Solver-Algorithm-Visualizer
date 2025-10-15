"""Player module"""


class Player:
    """Player class"""
    def __init__(self, start_pos):
        """Initialises"""
        self.position = start_pos

    def move(self, direction, maze):
        """Moves the player"""
        r, c = self.position
        if direction == "UP":
            new_pos = (r - 1, c)
        elif direction == "DOWN":
            new_pos = (r + 1, c)
        elif direction == "LEFT":
            new_pos = (r, c - 1)
        elif direction == "RIGHT":
            new_pos = (r, c + 1)
        else:
            return

        if maze.is_valid_move(new_pos):
            self.position = new_pos

    def get_position(self):
        """Returns the position of player"""
        return self.position
