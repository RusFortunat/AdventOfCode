"""
Day 3 solution for Advent of Code 2026, let's roll!!
"""

from pathlib import Path
import numpy as np

def read_input(path: Path) -> np.ndarray:
  cols = 0
  rows = 0
  with open(path, "r") as f:
    lines = f.read().splitlines()
    rows = len(lines)
    cols = len(lines[0]) if rows > 0 else 0

  m = np.zeros((rows, cols), dtype=int)
  with open(path, "r") as f:
    lines = f.read().splitlines()
    for i in range(rows):
      for j in range(cols):
        m[i, j] = 1 if lines[i][j] == "#" else 0

  return m

def count_squares(matrix: np.ndarray) -> int:
  squares_count = 0
  rows, cols = matrix.shape
  #print("Matrix: ", matrix)

  for i in range(rows):
    for j in range(cols):
      if matrix[i, j] == 1:
        for k in range(i + 1, rows):
          if matrix[k, j] == 1:
            distance = k - i
            if j + distance < cols:
              if matrix[i, j + distance] == 1:
                if matrix[k, j + distance] == 1 and matrix[i, j + distance] == 1:
                  squares_count += 1
              else:
                continue
          else:
            continue

  return squares_count

def count_rombes(matrix: np.ndarray) -> int:
    rombes_count = 0
    rows, cols = matrix.shape
    print("Matrix:\n", matrix)

    for i in range(rows): 
      for j in range(cols):
        if matrix[i, j] == 1:
          for k in range(i + 1, rows):
            for l in range(j, cols):
              if matrix[k, l] == 1:
                distance_x = k - i
                distance_y = l - j
                if l + distance_x < cols and i - distance_y >= 0 and j + distance_x < cols and k - distance_y >= 0:
                  if matrix[i - distance_y, j + distance_x] == 1 and matrix[k - distance_y, l + distance_x] == 1:
                    rombes_count += 1
                    print(f"Rombe found at: ({i}, {j}), ({k}, {l}), ({i - distance_y}, {j + distance_x}), ({k - distance_y}, {l + distance_x})")

    return rombes_count

def main():
  test_input_path = Path(__file__).parent / "resources/test_input_part1_1.txt"
  assert count_squares(read_input(test_input_path)) == 5, f"Test failed: {count_squares(read_input(test_input_path))} != 5"
  test_input_path_2 = Path(__file__).parent / "resources/test_input_part1_2.txt"
  assert count_squares(read_input(test_input_path_2)) == 30, f"Test failed: {count_squares(read_input(test_input_path_2))} != 30"
  test_input_path_3 = Path(__file__).parent / "resources/test_input_part1_3.txt"
  assert count_squares(read_input(test_input_path_3)) == 2, f"Test failed: {count_squares(read_input(test_input_path_3))} != 2"
  test_input_path_4 = Path(__file__).parent / "resources/test_input_part1_4.txt"
  assert count_squares(read_input(test_input_path_4)) == 2, f"Test failed: {count_squares(read_input(test_input_path_4))} != 2"

  input_path = Path(__file__).parent / "resources/input_part1.txt"
  print(f"Part 1 Solution: {count_squares(read_input(input_path))}")

  test_input_path = Path(__file__).parent / "resources/test_input_part2_1.txt"
  assert count_rombes(read_input(test_input_path)) == 196, f"Test failed: {count_rombes(read_input(test_input_path))} != 196"
  test_input_path = Path(__file__).parent / "resources/test_input_part2_2.txt"
  assert count_rombes(read_input(test_input_path)) == 5, f"Test failed: {count_rombes(read_input(test_input_path))} != 5"
  test_input_path = Path(__file__).parent / "resources/test_input_part2_3.txt"
  assert count_rombes(read_input(test_input_path)) == 6, f"Test failed: {count_rombes(read_input(test_input_path))} != 6"

  print(f"Part 2 Solution: {count_rombes(read_input(input_path))}")



if __name__ == "__main__":
  main()