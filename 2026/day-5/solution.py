"""
Day 5 of the Advent of Code

input: [9] [*9] [/2] [1->9] [oct] [bksp]

output:
0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
"""

from pathlib import Path

RESOURCES = Path(__file__).parent / "resources"

def read_path(path: Path) -> list[str]:
  with open(path, "r") as f:
    return f.read().splitlines()

def get_buttons(line: str) -> dict[str, list[str]]:
  raw_buttons = line.split(" ")
  print("raw_buttons: ", raw_buttons)
  buttons: dict[str, list[str]] = {}

  for button in raw_buttons:
    print("button: ", button)
    match button[1]:
      case "b":
        nums = []
        nums.append("1")
        buttons["bksp"] = nums
      case "o":
        nums = []
        nums.append("1")
        buttons["oct"] = nums
      case "/":  # [/5]
        nums = buttons.get("/", [])
        nums.append(button[2])
        buttons["/"] = nums
      case "*":  # [*3]
        nums = buttons.get("*", [])
        nums.append(button[2])
        buttons["*"] = nums
      case c if c.isdigit():
        if len(button) == 3:  # just a single digit
          nums = buttons.get("digits", [])
          nums.append(button[1])
          buttons["digits"] = nums
        elif len(button) == 6 and button[2] == "-":  
          # changes all instances of one digit to another, e.g., 101 to 808 for 1->8
          transform_commands = buttons.get("transform", [])
          transform_command = button[1:5]
          transform_commands.append(transform_command)
          buttons["transform"] = transform_commands

  return buttons

def press_a_button(
    old_set: set[int], 
    buttons: dict[str, list[str]],
    guard: bool
  ) -> set[int]:

  new_set: set[int] = set()
    
  for num in old_set:
    for key in buttons.keys():
      match key:
        case "*":
          for item in buttons["*"]:
            result = num * int(item)
            if guard and result > 9999:
              result = num
            new_set.add(result)
        case "/":
          for item in buttons["/"]:
            result = num // int(item)  # floor division
            new_set.add(result)
        case "bksp":
          result = num // 10  # emulate backspace
          new_set.add(result)
        case "oct":
          result = int(format(num, 'o'))
          if guard and result > 9999:
            result = num
          #print("oct of ", num, " is ", result)
          new_set.add(result)
        case "transform":
          for command in buttons["transform"]:
            result = transform_num(num, command)
            if guard and result > 9999:
              result = num
            new_set.add(result)
        case "digits":
          for digit in buttons["digits"]:
            result = int(str(num) + str(digit))
            if guard and result > 9999:
              result = num
            new_set.add(result)

  return new_set

# command example: 0->9
def transform_num(num: int, command: str) -> int:
  old_digit = command[0]
  new_digit = command[3]

  transformed_num = str(num).replace(old_digit, new_digit)
  return int(transformed_num)

def press_button_N_times(
    times_to_press: int,
    starting_digit: int, 
    buttons: dict[str, list[str]],
    guard: bool
  ) -> set[int]:
  
  # you have a non-zero digit as input
  first_iteration = set()
  next_iteraction = set()
  first_iteration.add(starting_digit)

  for n in range(times_to_press):
    next_iteraction = press_a_button(first_iteration, buttons, guard)
    first_iteration = next_iteraction

  return next_iteraction

def solution(path: Path) -> int:
  lines = read_path(path)

  buttons = get_buttons(lines[0])
  print("buttons: ", buttons)

  # the path can only start with a digit or transformation from zero
  final_set = set()
  for digit in buttons["digits"]:
    new_set = press_button_N_times(2, int(digit), buttons, False)
    final_set.update(new_set)

  for transform in buttons["transform"]:
    if transform[0] == "0":
      new_set = press_button_N_times(2, int(transform[3]), buttons, False)
      final_set.update(new_set)

  total_sum = 0
  for num in final_set:
    total_sum += num

  return total_sum


def solution_part2(path: Path) -> int:
  lines = read_path(path)

  buttons = get_buttons(lines[0])
  print("buttons: ", buttons)

  # i am too lazy to rewrite the press_button_N_times() method
  final_set = set()
  for digit in buttons["digits"]:
    new_set = press_button_N_times(999, int(digit), buttons, True)
    final_set.update(new_set)

  for transform in buttons["transform"]:
    if transform[0] == "0":
      new_set = press_button_N_times(999, int(transform[3]), buttons, True)
      final_set.update(new_set)


  total_sum = 0
  for num in final_set:
    total_sum += num

  return total_sum


def check(filename: str, expected: int) -> None:
  result = solution(RESOURCES / filename)
  assert result == expected, f"{filename}: got {result}, expected {expected}"

def check2(filename: str, expected: int) -> None:
  result = solution_part2(RESOURCES / filename)
  assert result == expected, f"{filename}: got {result}, expected {expected}"


def main():
  for filename, expected in [
    ("test_input_part1.txt", 4268)
  ]:
    check(filename, expected)

  print("All tests for part 1 passed!")

  input = RESOURCES / "input_part1.txt"
  print("Solution to part 1: ", solution(input))

  for filename, expected in [
    ("test_input_part1.txt", 35332647)
  ]:
    check2(filename, expected)

  print("All tests for part 2 passed!")

  print("Solution to part 2: ", solution_part2(input))


if __name__ == "__main__":
  main()