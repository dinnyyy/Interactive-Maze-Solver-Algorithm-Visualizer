"""Create dummy module"""


class DummyMaze:  # pylint: disable=too-few-public-methods
    """Dummy maze class"""
    def __init__(self, rows, cols, walls, exit_pos):
        self.rows = rows
        self.cols = cols
        self._walls = set(walls)
        self._exit = exit_pos

    def is_wall(self, pos):
        """Dummy is wall function"""
        return pos in self._walls

    def get_exit(self):
        """Dummy get exit function"""
        return self._exit


class DummyPlayer:  # pylint: disable=too-few-public-methods
    """Dummy player class"""
    def __init__(self, pos):
        self._pos = pos

    def get_position(self):
        """Dummy get position"""
        return self._pos
