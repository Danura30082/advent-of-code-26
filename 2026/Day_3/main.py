#!/usr/bin/env python3

# https://adventofcode.com/2026/day/3

from pathlib import Path
input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    input_str = f.read()


import numpy as np

def str_to_matrix(input_str):
    matrix = [[str(char) for char in line] for line in input_str.splitlines()]    
    return matrix

def check_if_square(matrix,top_left: tuple,top_right: tuple):
    bound=min(len(matrix[0]),len(matrix))
    y_topL,x_topL=top_left
    y_topR,x_topR=top_right
    x_diff=x_topR-x_topL
    y_diff=y_topR-y_topL
    lower_left= 0<= x_topL-y_diff < bound and 0<= y_topL+x_diff < bound and matrix[y_topL+x_diff][x_topL-y_diff] =="#"
    lower_right= 0<= x_topR-y_diff < bound and 0<= y_topR+x_diff < bound and matrix[y_topR+x_diff][x_topR-y_diff] =="#"
    return lower_right and lower_left


def puzzle_1(input_str):
    matrix=str_to_matrix(input_str)
    count=0
    for y in range(len(matrix)):
        for x in range(len(matrix[0])):
            if matrix[y][x] == "#":
                for i in range(1,len(matrix[0])-x):
                    if matrix[y][x+i] == "#" and check_if_square(matrix,top_left=(y,x),top_right=(y,x+i)):
                        count+=1
    return count

def puzzle_2(input_str):
    matrix=str_to_matrix(input_str)
    count=0
    for y in range(len(matrix)):
        for x in range(len(matrix[0])):
            if matrix[y][x] == "#":
                for i in range(1,len(matrix[0])-x):
                    for j in range(len(matrix[0])-y):
                        if matrix[y+j][x+i] == "#" and check_if_square(matrix,top_left=(y,x),top_right=(y+j,x+i)):
                            count+=1
    return count


# region puzzle 1 tests
assert puzzle_1("""
#...#
.....
.....
.....
#...#
""".strip()) == 1

assert puzzle_1("""
.#..#
.....
.....
.#..#
.....
""".strip()) == 1

assert puzzle_1("""
.....
.....
.##..
.##..
.....
""".strip()) == 1

assert puzzle_1("""
#.###
.##.#
##.##
.#.#.
.##.#
""".strip()) == 1

assert puzzle_1("""
#..#
.##.
.##.
#..#
""".strip()) == 2

assert puzzle_1("""
#...#
.....
..#.#
.....
#.#.#
""".strip()) == 2

assert puzzle_1("""
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""".strip()) == 2

assert puzzle_1("""
.##..
.##.#
.....
#.##.
..##.
""".strip()) == 2

assert puzzle_1("""
#.#.#
.....
#.#.#
.....
#.#.#
""".strip()) == 5

assert puzzle_1("""
#####
#####
#####
#####
#####
""".strip()) == 30
# endregion

# region puzzle 2 tests
assert puzzle_2("""
#...#
.....
.....
.....
#...#
""".strip()) == 1

assert puzzle_2("""
.#...
....#
.....
#....
...#.
""".strip()) == 1

assert puzzle_2("""
..#..
.....
#...#
.....
..#..
""".strip()) == 1

assert puzzle_2("""
....#..
.......
#......
.......
......#
.......
..#....
""".strip()) == 1

assert puzzle_2("""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""".strip()) == 6

assert puzzle_2("""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""".strip()) == 6

assert puzzle_2("""
#.###
.##.#
##.##
.#.#.
.##.#
""".strip()) == 5

assert puzzle_2("""
#######
#######
#######
#######
#######
#######
#######
""".strip()) == 196
# endregion

if __name__ == "__main__":
    print(puzzle_1(input_str))
    print(puzzle_2(input_str))