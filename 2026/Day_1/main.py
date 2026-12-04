#!/usr/bin/env python3

# https://adventofcode.com/2026/day/1

from pathlib import Path
input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    input_str = f.read()
    

from collections import Counter


def format (input_str):
    list_str = input_str.split()
    count_dict = Counter(list_str)
    res = sorted(count_dict, key=count_dict.get, reverse=True)
    return list(map(int,res))


def puzzle_1(input_str):
    list_int = format(input_str)
    return list_int[0]*list_int[1]*list_int[2]

def puzzle_2(input_str):
    list_int = format(input_str)
    return list_int[len(list_int)-3]*list_int[len(list_int)-1]*list_int[len(list_int)-2]

# region puzzle 1 tests
assert puzzle_1("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")== 186276
# endregion

# region puzzle 2 tests
assert puzzle_2("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")==193050
# endregion

if __name__ == "__main__":
    print(puzzle_1(input_str))
    print(puzzle_2(input_str))