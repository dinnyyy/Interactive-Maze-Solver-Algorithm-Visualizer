"""Test maze module"""
import unittest
from src.logic.maze import Maze


class TestMaze(unittest.TestCase):
    """Test maze class"""
    def setUp(self):
        self.maze = Maze(3, 3)

    def test_entrance_exist(self):
        """See if an entrance exists"""
        self.assertTrue(self.maze.is_in_bounds(self.maze.get_entrance()))

    def test_exit_exists(self):
        """See if an exit exists"""
        self.assertTrue(self.maze.is_in_bounds(self.maze.get_exit()))

    def test_set_path_is_wall(self):
        """See if setting a path as a wall works"""
        self.maze.set_path((1, 1))
        self.assertFalse(self.maze.is_wall((1, 1)))
        self.assertTrue(self.maze.is_wall((1, 2)))

    def test_invalid_move(self):
        """Test for an invalid move"""
        self.maze.set_path((1, 1))
        self.assertFalse(self.maze.is_valid_move((-1, 0)))
        self.assertTrue(self.maze.is_valid_move((1, 1)))
