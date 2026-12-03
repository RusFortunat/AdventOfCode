"""
Day 2 of the Advent of Code 2026
"""

from pathlib import Path

distance_map = {
  "r": "oygbvr",
  "o": "ygbvro",
  "y": "gbvroy",
  "g": "bvroyg",
  "b": "vroygb",
  "v": "roygbv",
}

reverse_distance_map = {
  "r": "rvbgyo",
  "o": "orvbgy",
  "y": "yorvbg",
  "g": "gyorvb",
  "b": "bgyorv",
  "v": "vbgyor",
}

def read_input(path: Path) -> str:
  with open(path, "r") as f:
    return f.read().strip()


def solution(input_path: Path) -> int:
  input_data = read_input(input_path)

  total_distance = distance_map["r"].index(input_data[0]) + 1
  for i in range(len(input_data) - 1):
    current_color = input_data[i]
    next_color = input_data[i + 1]

    if current_color in distance_map:
      distance = distance_map[current_color].index(next_color) + 1
      total_distance += distance

  return total_distance

def frequency_map(input_data: str) -> dict[str, int]:
  #print("Input data: ", input_data)
  freq_map = {}
  for color in input_data:
    if color in freq_map:
      freq_map[color] += 1
    else:
      freq_map[color] = 1
  return freq_map

def part2_solution(input_path: Path) -> int:
  #print("Input data: ", read_input(input_path))
  input_data = read_input(input_path)
  freq_map = frequency_map(input_data)
  #print("Frequency map: ", freq_map)

  total_distance = 0
  color="r"
  while freq_map:
    #print("Current color: ", color)
    for next_color in reverse_distance_map[color]:
      if next_color in freq_map:
        #print("Chosen next color: ", next_color)
        total_distance += distance_map[color].index(next_color) + 1
        #print("Distance added: ", distance_map[color].index(next_color) + 1)
        color = next_color

        freq_map[next_color] -= 1
        if freq_map[next_color] == 0:
          del freq_map[next_color]
        
        break

  print("Total distance: ", total_distance)  
  return total_distance


def main():
  print("Second day of the Advent of Code, lets goo!")

  test_path_1 = Path(__file__).parent / "test_input_part1.txt"
  assert solution(test_path_1) == 16, f"Test failed: {solution(test_path_1)} != 16"
  test_path_2 = Path(__file__).parent / "test_input_part1_2.txt"
  assert solution(test_path_2) == 11, f"Test failed: {solution(test_path_2)} != 11"
  test_path_3 = Path(__file__).parent / "test_input_part1_3.txt"
  assert solution(test_path_3) == 35, f"Test failed: {solution(test_path_3)} != 35"
  print("Tests for part 1 passed!")

  path = Path(__file__).parent / "input_part1.txt"
  print(f"Part 1 Solution: {solution(path)}")

  test_path_1 = Path(__file__).parent / "test_input_part2_1.txt"
  assert part2_solution(test_path_1) == 32, f"Test failed: {part2_solution(test_path_1)} != 32"
  test_path_2 = Path(__file__).parent / "test_input_part2_2.txt"
  assert part2_solution(test_path_2) == 33, f"Test failed: {part2_solution(test_path_2)} != 33"
  test_path_3 = Path(__file__).parent / "test_input_part2_3.txt"
  assert part2_solution(test_path_3) == 55, f"Test failed: {part2_solution(test_path_3)} != 55"
  test_path_4 = Path(__file__).parent / "test_input_part2_4.txt"
  assert part2_solution(test_path_4) == 103, f"Test failed: {part2_solution(test_path_4)} != 103"
  print("Tests for part 2 passed!")

  print(f"Part 2 Solution: {part2_solution(path)}")

if __name__ == "__main__":
  main()