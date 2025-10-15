import unittest
import sys
from src.logic.maze import Maze
from src.logic.generator_prims import generate_prims  


class TestMazeSizeLimit(unittest.TestCase):
    
    def test_small_sizes_work(self):
        """Test that small maze sizes work"""
        for size in [5, 11, 21, 31]:
            with self.subTest(size=size):
                maze = Maze(size, size)
                try:
                    generated_maze = generate_prims(maze)
                    self.assertIsNotNone(generated_maze)
                    print(f"Size {size}: SUCCESS")
                except RecursionError:
                    self.fail("Error")
    
    def test_probe_larger_sizes(self):
        """Test various larger sizes to find where recursion fails"""
        test_sizes = [51, 71, 91, 101, 121, 151, 201]
        
        for size in test_sizes:
            with self.subTest(size=size):
                maze = Maze(size, size)
                try:
                    generated_maze = generate_prims(maze)
                    self.assertIsNotNone(generated_maze)
                    print(f"Size {size}: SUCCESS")
                except RecursionError:
                    print(f"Size {size}: RECURSION ERROR")
    
    def test_find_exact_limit(self):
        """Find the exact size where recursion limit is hit"""
        print(f"Current recursion limit: {sys.getrecursionlimit()}")
        
        # Start with a wide range to find approximate bounds
        low, high = 10, 500
        last_working_size = 10
        
        for test_size in [25, 50, 75, 100, 125, 150, 200, 300]:
            maze = Maze(test_size, test_size)
            try:
                generate_prims(maze)
                last_working_size = test_size
                print(f"Size {test_size}: SUCCESS")
                low = test_size
            except RecursionError:
                print(f"Size {test_size}: RECURSION ERROR")
                high = test_size
                break
        
        # Binary search to find the exact limit
        while low <= high and (high - low) > 1:
            mid = (low + high) // 2
            maze = Maze(mid, mid)
            
            try:
                generate_prims(maze)
                last_working_size = mid
                low = mid
                print(f"Size {mid}: SUCCESS")
            except RecursionError:
                high = mid
                print(f"Size {mid}: RECURSION ERROR")
        
        print(f"Maximum working size found: {last_working_size}")
        self.assertGreaterEqual(last_working_size, 10)  # Should work for small sizes


if __name__ == '__main__':
    # Run with verbose output to see the print statements
    unittest.main(verbosity=2)