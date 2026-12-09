"""
Day 6 of Advent of Code

input:
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

output:
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
"""

from pathlib import Path
import numpy as np

RESOURCES = Path(__file__).parent / "resources"

def read_path(path: Path) -> list[str]:
  with open(path, "r") as f:
    return f.read().splitlines()

# this will fail miserably for rectandular grid
def construct_diagonal(lines: list[str]) -> list[str]:
  # construct the map with all numbers
  nums_dict = {}
  for line in lines:
    kv = line.split("-")
    key = kv[0]
    values = kv[1].split(",")

    nums = nums_dict.get(key, [])
    nums.extend(values)
    nums_dict[key] = nums

    # backfill 
    for val in values:
      nums = nums_dict.get(val, [])
      nums.append(key)
      nums_dict[val] = nums

  print("nums_dict: ", nums_dict)

  # we assume the grid is either rectandular or square, has no holes,
  # and is fully connected -- with this, we can start from the corner
  # and fully reconstruct the grid
  selected_corner = None
  for key in nums_dict:
    vals = nums_dict[key]
    if len(vals) == 2:
      selected_corner = key
      break
  print("selected_corner: ", selected_corner)

  # i will do an overkill and create the matrix of size N^2, where N
  # is the total number of elements
  # N = len(nums_dict.keys())
  # matrix = np.zeros((N, N))
  
  # i think the matrix is not needed, we can just go over the diagonal
  diagonal = []
  diagonal.append(selected_corner)
  old_neighbors = []

  current_position = selected_corner

  while current_position is not None:
    neighbors = [num for num in nums_dict[current_position] if num not in old_neighbors]
    print("neighbors: ", neighbors)

    candidates = []
    for neighbor in neighbors:
      new_nums = [num for num in nums_dict[neighbor] if num not in diagonal]
      candidates.extend(new_nums)

    match = None
    search_duplicate = []
    for candidate in candidates:
      if candidate not in search_duplicate:
        search_duplicate.append(candidate)
      else:
        match = candidate
        break
    print("candidates: ", candidates)
    print("match: ", match)

    if match is not None:
      diagonal.append(match)
  
    current_position = match

    old_neighbors.extend(neighbors)

  return diagonal


def solution(path: Path) -> int:
  lines = read_path(path)

  diagonal = construct_diagonal(lines)
  print("diagonal: ", diagonal)

  center = len(diagonal) // 2

  return int(diagonal[center])

def check(filename: str, expected: int):
  result = solution(RESOURCES / filename)
  assert result == expected, f"{filename}: got {result}, expected {expected}"

def main():
  for filename, expected in [
    ("test_input_part1.txt", 6)
  ]:
    check(filename, expected)

  print("All tests pass!")

  input = RESOURCES / "input_part1.txt"
  print("Solution to part 1: ", solution(input))

if __name__ == "__main__":
  main()
