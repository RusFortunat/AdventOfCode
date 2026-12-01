"""
Day 1 of the Advent of Code 2026
"""
import math
from pathlib import Path

def read_input(path: Path) -> list[str]:
  with open(path, "r") as f:
    return f.read().splitlines()

def frequency_counter(lines: list[str]) -> dict[int, int]:
  int_and_freq = {}
  for line in lines:
    num = int(line)
    if num in int_and_freq:
      int_and_freq[num] += 1
    else:
      int_and_freq[num] = 1
  return int_and_freq

def part1_solution(path: Path) -> int:
  lines = read_input(path)
  freq_map = frequency_counter(lines)

  # three most frequent IDs
  most_frequent_ids = sorted(freq_map.items(), key=lambda x: x[1], reverse=True)[:3]

  return math.prod([id[0] for id in most_frequent_ids])

def part2_solution(path: Path) -> int:
  lines = read_input(path)
  freq_map = frequency_counter(lines)

  # three least frequent IDs
  least_frequent_ids = sorted(freq_map.items(), key=lambda x: x[1], reverse=False)[:3]

  return math.prod([id[0] for id in least_frequent_ids])

def main():
  print("First day of the Advent of Code, lets goo!")

  # Part 1
  test_path = Path(__file__).parent / "test_input_part1.txt"
  assert part1_solution(test_path) == 186276, f"Test failed: {part1_solution(test_path)} != 186276"
  print("Part 1 Test passed!")
  
  path = Path(__file__).parent / "input_part1.txt"
  print(f"Part 1 Solution: {part1_solution(path)}")

  # Part 2
  test_path = Path(__file__).parent / "test_input_part1.txt"
  assert part2_solution(test_path) == 193050, f"Test failed: {part2_solution(test_path)} != 193050"
  print("Part 2 Test passed!")
  
  path = Path(__file__).parent / "input_part1.txt"
  print(f"Part 2 Solution: {part2_solution(path)}")

if __name__ == "__main__":
  main()

