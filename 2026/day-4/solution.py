"""
Day 4: Camp Cleanup
"""

from pathlib import Path
#from itertools import permutations

RESOURCES = Path(__file__).parent / "resources"

def read_input(path: Path) -> list[str]:
  with open(path, "r") as f:
    return f.read().splitlines()


def find_cost_per_line(line: str) -> int:
  # find unique letters, cost >= unique letters
  starting_cost = len(set([ch for ch in line if ch != '?']))
  #print("line: ", line)
  #print("starting_cost: ", starting_cost)

  # start with block of ??? for cost = 3 for example, and as 
  # you traverse the line, fill ??? with letters when the overlap happen
  # if conflict emerges, start again with cost + 1, i.e. ????
  cost = max(starting_cost, 1)
  while True:
    seq = ["?"] * cost  # starting seq
    # go over line chunks of size "cost"
    reached_end = True
    for i in range (int(len(line) / cost) + 1):
      chunk = line[cost * i : cost * (i + 1)]
      # crosscompare
      for c in range(len(chunk)):
        if chunk[c] != "?":
          if seq[c] == "?":
            seq[c] = chunk[c]
          else:
            if seq[c] != chunk[c]:
              reached_end = False
              break

    if not reached_end:
      cost += 1
    else:
      break

  return cost

def solution(path: Path) -> int:
  lines = read_input(path)
  total_cost = 0

  # ?rv
  # o??v???y
  # ??bg?v??
  # ??b?????
  # ???
  for line in lines:
    cost = find_cost_per_line(line)
    #print("cost: ", cost)

    total_cost += cost
  
  return total_cost


def solution_part2(path: Path) -> int:
  # transform input into a single long line
  lines = read_input(path)
  single_line = "".join(lines)
  #print(single_line)

  cost = find_cost_per_line(single_line)

  return cost


def check(filename: str, expected: int, tilted: bool) -> None:
    result = solution(RESOURCES / filename)
    assert result == expected, f"{filename}: got {result}, expected {expected}"

def check2(filename: str, expected: int, tilted: bool) -> None:
  result = solution_part2(RESOURCES / filename)
  assert result == expected, f"{filename}: got {result}, expected {expected}"


def main():
  for filename, expected in [
    ("test_input_part1.txt", 16),
  ]:
    check(filename, expected, tilted=False)
  print("All tests for part 1 passed!")

  input = RESOURCES / "input_part1.txt"
  print("Solution to Part 1: ", solution(input))

  for filename, expected in [
    ("test_input_part2.txt", 16),
  ]:
    check2(filename, expected, tilted=False)
  print("All tests for part 2 passed!")

  print("Solution to Part 2: ", solution_part2(input))

if __name__== "__main__":
  main()