"""Test player module"""
import unittest
from src.logic.maze import Maze
from src.logic.player import Player


class TestPlayer(unittest.TestCase):
    """Test player class"""
    def setUp(self):
        self.maze = Maze(3, 3)
        self.player = Player((0, 0))

    def test_player_start(self):
        """See if start position is 0,0"""
        self.assertEqual(self.player.get_position(), (0, 0))

    def test_cannot_walk_into_wall(self):
        """See if a player cannot walk into a wall"""
        self.player.move("RIGHT", self.maze)
        self.assertEqual(self.player.get_position(), (0, 0))

    def test_can_move_on_path(self):
        """See if a place can walk on a path"""
        self.maze.set_path((0, 0))
        self.maze.set_path((0, 1))
        self.player.move("RIGHT", self.maze)
        self.assertEqual(self.player.get_position(), (0, 1))

    def test_walk(self):
        """Testing walking a whole path"""
        self.maze = Maze(4, 4)
        self.player = Player((0, 0))
        for i in range(4):
            for j in range(4):
                self.maze.set_path((i, j))
        self.player.move("RIGHT", self.maze)
        self.player.move("DOWN", self.maze)
        self.player.move("LEFT", self.maze)
        self.player.move("UP", self.maze)
        self.player.move("UNKNOWN", self.maze)
