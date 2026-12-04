#!/usr/bin/env python3

# https://adventofcode.com/2015/day/1

from pathlib import Path
input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    input_str = f.read()

from collections import Counter


def puzzle_1(input_str):
    count_dict = Counter(input_str)
    return count_dict["("]-count_dict[")"]

def puzzle_2(input_str):
    count=0
    for i in range(len(input_str)):
        if input_str[i] == "(":
            count += 1
        if input_str[i] == ")":
            count -= 1
        if count<0:
            return i + 1
        

# region puzzle 1 tests
assert puzzle_1("(())") == 0
assert puzzle_1("()()") == 0
assert puzzle_1("(((") == 3
assert puzzle_1("(()(()(") == 3
assert puzzle_1("))(((((") == 3
assert puzzle_1("())") == -1
assert puzzle_1("))(") == -1
assert puzzle_1(")))") == -3
assert puzzle_1(")())())") == -3
# endregion

# region puzzle 2 tests
assert puzzle_2(")") == 1
assert puzzle_2("()())") == 5
# endregion

if __name__ == "__main__":
    print(puzzle_1(input_str))
    print(puzzle_2(input_str))