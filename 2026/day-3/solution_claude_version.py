"""
Day 3 of Advent of Code 2026: count squares whose four corners are all '#'.

Part 1 counts squares with sides parallel to the grid.
Part 2 counts squares at any angle (tilted ones too).
"""

from itertools import permutations
from pathlib import Path

import numpy as np

RESOURCES = Path(__file__).parent / "resources"


def read_input(path: Path) -> np.ndarray:
    """Read the grid as a 0/1 matrix, with 1 where there is a '#'."""
    lines = path.read_text().splitlines()
    return np.array([[ch == "#" for ch in line] for line in lines], dtype=int)


def count_squares(grid: np.ndarray, tilted: bool = False) -> int:
    """
    Count squares whose four corners are all 1.

    Each square is found from one of its sides, going from corner `a` to
    corner `b`. Turning that side 90 degrees gives the other two corners.
    The side must point down (dr > 0) and not to the left (dc >= 0).
    That way each square is counted exactly once.
    """
    # Keep the '#' positions in a set, so "is there a '#' here?" is a fast
    # lookup. A position outside the grid is simply not in the set, so no
    # bounds checks are needed.
    points = {(int(r), int(c)) for r, c in np.argwhere(grid == 1)}

    count = 0
    for (r1, c1), (r2, c2) in permutations(points, 2):
        dr, dc = r2 - r1, c2 - c1
        if dr <= 0 or dc < 0:
            continue
        if not tilted and dc != 0:
            continue
        # The side (dr, dc) turned 90 degrees is (-dc, dr).
        if (r1 - dc, c1 + dr) in points and (r2 - dc, c2 + dr) in points:
            count += 1
    return count


def check(filename: str, expected: int, tilted: bool) -> None:
    result = count_squares(read_input(RESOURCES / filename), tilted)
    assert result == expected, f"{filename}: got {result}, expected {expected}"


def main() -> None:
    for filename, expected in [
        ("test_input_part1_1.txt", 5),
        ("test_input_part1_2.txt", 30),
        ("test_input_part1_3.txt", 2),
        ("test_input_part1_4.txt", 2),
    ]:
        check(filename, expected, tilted=False)

    for filename, expected in [
        ("test_input_part2_1.txt", 196),
        ("test_input_part2_2.txt", 5),
        ("test_input_part2_3.txt", 6),
    ]:
        check(filename, expected, tilted=True)

    grid = read_input(RESOURCES / "input_part1.txt")
    print(f"Part 1 Solution: {count_squares(grid)}")
    print(f"Part 2 Solution: {count_squares(grid, tilted=True)}")


if __name__ == "__main__":
    main()
