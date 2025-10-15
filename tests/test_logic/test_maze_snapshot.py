import pytest
import os
import random
import pygame
from PIL import Image, ImageChops
from src.logic.maze import Maze
from src.logic.generator_prims import generate_prims
from src.pygame.draw_maze import draw_maze
from tests.test_logic.solver_for_testing import bfs_solver

# Directory where snapshot images are stored. When a snapshot does not
# exist we create it and skip the test so the developer can inspect the
# generated file. Subsequent runs will compare against the saved
# snapshot.
SNAPSHOT_DIR = os.path.join(os.path.dirname(__file__), "snapshots")
os.makedirs(SNAPSHOT_DIR, exist_ok=True)


def surface_to_pil(surface):
    """Convert a pygame Surface into a PIL Image.

    The conversion uses RGB pixel data and preserves the surface size.
    This helper is used by the snapshot tests to compare rendered
    output with stored reference images.
    """
    data = pygame.image.tostring(surface, 'RGB')
    size = surface.get_size()
    return Image.frombytes('RGB', size, data)


def compare_images(img1, img2, tolerance=0):
    """Return (match, diff_image) where match is True when images are
    identical within a given tolerance.

    The function computes an absolute per-pixel difference image and
    reduces it to a single numeric score then a tolerance of 0 requires 
    exact pixel equality compared to small non zero
    tolerances allowing for tiny differences 
    """
    diff = ImageChops.difference(img1, img2)
    bbox = diff.getbbox()
    if bbox is None:
        return True, None  # Images are identical
    diff_score = sum(diff.histogram())
    if diff_score <= tolerance:
        return True, None
    return False, diff

@pytest.mark.parametrize("rows, cols, cell_size", [
    (3, 3, 40),   # Small maze
    (10, 10, 20), # Medium maze
    (20, 20, 10), # Large maze
])
@pytest.mark.parametrize("seed", [123, 999])
def test_maze_snapshot_seeds_and_sizes(rows, cols, cell_size, seed):
    """Render a maze for a given seed or size and compare to a stored
    snapshot image.

    Behaviour:
    - If the reference snapshot doesn't exist then create it and skip the
      test
    - If the snapshot exists then compare pixel-for-pixel
    """
    random.seed(seed)
    pygame.init()
    surface = pygame.Surface((cols * cell_size, rows * cell_size))
    maze = Maze(rows, cols)
    generate_prims(maze)
    draw_maze(surface, maze, cell_size, update_display=False)
    img = surface_to_pil(surface)

    snapshot_name = f"maze_{rows}x{cols}_seed_{seed}.png"
    snapshot_path = os.path.join(SNAPSHOT_DIR, snapshot_name)
    if not os.path.exists(snapshot_path):
        # First run: store the snapshot and skip so tests remain
        # deterministic across developer machines after approval
        img.save(snapshot_path)
        pygame.quit()
        pytest.skip(f"Snapshot created for {rows}x{cols} seed {seed} rerun test to compare")

    ref_img = Image.open(snapshot_path)
    match, diff = compare_images(img, ref_img, tolerance=0)
    if not match:
        diff_path = os.path.join(SNAPSHOT_DIR, f"maze_{rows}x{cols}_seed_{seed}_diff.png")
        diff.save(diff_path)
    pygame.quit()
    assert match, f"Visual output for {rows}x{cols} seed {seed} does not match snapshot. See {diff_path}"

def draw_solution_path(surface, path, cell_size, color=(255, 255, 0)):
    """Overlay a solution path onto a pygame Surface.

    The path is a sequence of row, col) positions. This helper draws
    filled rounded rectangles so the path is visible in generated
    snapshots
    """
    import pygame
    for pos in path:
        r, c = pos
        rect = (c*cell_size, r*cell_size, cell_size, cell_size)
        pygame.draw.rect(surface, color, rect, border_radius=5)

@pytest.mark.parametrize("rows, cols, cell_size, seed", [
    (10, 10, 20, 123),
    (10, 10, 20, 999),
])
def test_maze_snapshot_with_solution(rows, cols, cell_size, seed):
    """Generate a maze then draw the solution path and compare to a
    stored snapshot. The behaviour mirrors `test_maze_snapshot_seeds_and_sizes`.
    """
    random.seed(seed)
    pygame.init()
    surface = pygame.Surface((cols * cell_size, rows * cell_size))
    maze = Maze(rows, cols)
    generate_prims(maze)
    draw_maze(surface, maze, cell_size, update_display=False)
    path = bfs_solver(maze, maze.get_entrance(), maze.get_exit())
    if path:
        draw_solution_path(surface, path, cell_size)
    img = surface_to_pil(surface)

    snapshot_name = f"maze_{rows}x{cols}_seed_{seed}_solution.png"
    snapshot_path = os.path.join(SNAPSHOT_DIR, snapshot_name)
    if not os.path.exists(snapshot_path):
        img.save(snapshot_path)
        pygame.quit()
        pytest.skip(f"Snapshot created for {rows}x{cols} seed {seed} solution rerun test to compare")

    ref_img = Image.open(snapshot_path)
    match, diff = compare_images(img, ref_img, tolerance=0)
    if not match:
        diff_path = os.path.join(SNAPSHOT_DIR, f"maze_{rows}x{cols}_seed_{seed}_solution_diff.png")
        diff.save(diff_path)
    pygame.quit()
    assert match, f"Visual output for {rows}x{cols} seed {seed} solution does not match snapshot. See {diff_path}"