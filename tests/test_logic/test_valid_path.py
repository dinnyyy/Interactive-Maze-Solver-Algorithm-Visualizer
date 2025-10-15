"""Test black box"""
import unittest
from src.logic.maze import Maze
from src.logic.player import Player


class TestMazePlayerBlackBox(unittest.TestCase):
    def test_no_path_to_exit(self):
        """Test that the player cannot reach the exit if there is no valid path"""
        self.maze = Maze(3, 3)
        # All cells are walls except entrance and exit
        for r in range(3):
            for c in range(3):
                self.maze.grid[r][c] = True
        self.maze.set_path((0, 0))  # entrance
        self.maze.set_path((2, 2))  # exit
        self.maze.entrance = (0, 0)
        self.maze.exit = (2, 2)
        player = Player(self.maze.get_entrance())
        moves = ["RIGHT", "DOWN", "DOWN", "RIGHT"]
        for move in moves:
            player.move(move, self.maze)
        self.assertNotEqual(player.get_position(), self.maze.get_exit())

    def test_cannot_move_outside_maze(self):
        """Test that the player cannot move outside the maze boundaries"""
        self.maze = Maze(2,2)
        player = Player(self.maze.get_entrance())
        moves = ["UP", "LEFT"]
        for move in moves:
            player.move(move, self.maze)
        self.assertEqual(player.get_position(), self.maze.get_entrance())

    def test_cannot_move_through_walls(self):
        """Test that the player cannot move through walls"""
        self.maze = Maze(3, 3)
        for r in range(3):
            for c in range(3):
                self.maze.grid[r][c] = True
        self.maze.set_path((0, 0))
        self.maze.set_path((0, 1))
        self.maze.entrance = (0, 0)
        self.maze.exit = (2, 2)
        player = Player(self.maze.get_entrance())
        player.move("DOWN", self.maze)  # wall
        self.assertEqual(player.get_position(), (0, 0))

    def test_remain_at_entrance_no_moves(self):
        """Test that the player remains at the entrance if no moves are made"""
        self.maze = Maze(2,2)
        player = Player(self.maze.get_entrance())
        self.assertEqual(player.get_position(), self.maze.get_entrance())

    def test_alternate_valid_path(self):
        """Test that the player can reach the exit using a different valid path"""
        self.maze = Maze(3, 3)
        for r in range(3):
            for c in range(3):
                self.maze.grid[r][c] = True
        for cell in [(0,0),(1,0),(2,0),(2,1),(2,2)]:
            self.maze.set_path(cell)
        self.maze.entrance = (0, 0)
        self.maze.exit = (2, 2)
        player = Player(self.maze.get_entrance())
        moves = ["DOWN", "DOWN", "RIGHT", "RIGHT"]
        for move in moves:
            player.move(move, self.maze)
        self.assertEqual(player.get_position(), self.maze.get_exit())
