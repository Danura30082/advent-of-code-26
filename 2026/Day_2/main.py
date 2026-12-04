#!/usr/bin/env python3

# https://adventofcode.com/2026/day/2

from pathlib import Path
input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    input_str = f.read()


from collections import Counter
SEQUENCE="roygbv"

def sequence_to_int(input_lettre):
    input_lettre = input_lettre.replace("r","0")
    input_lettre = input_lettre.replace("o","1")
    input_lettre = input_lettre.replace("y","2")
    input_lettre = input_lettre.replace("g","3")
    input_lettre = input_lettre.replace("b","4")
    input_lettre = input_lettre.replace("v","5")
    return input_lettre

def rearrange (input):
    count = Counter(input)
    output=""
    for i in range(len(SEQUENCE)):
        output+= SEQUENCE[-i]* count[SEQUENCE[-i]]
    return output
    
    
    
def puzzle_1(input_str):
    input_number = sequence_to_int(input_str)
    input_number= "0"+input_number
    distance=0
    for i in range(len(input_number)-1):
        increment=1
        while (int(input_number[i]) + increment) % 6 != int(input_number[i+1]):
            increment+=1
        distance += increment
    return distance    
    
def puzzle_2(input_str):
    return puzzle_1(rearrange(input_str))
        
# region puzzle 1 tests
assert puzzle_1("roygbv")==11
assert puzzle_1("vbgyor")==30
assert puzzle_1("vvvvvv")==35
# endregion

# region puzzle 2 tests
assert puzzle_2("vrvbvg")==33
assert puzzle_2("groovyyoyo")==55
assert puzzle_2("roygbvroygbvroygbv")==103
# endregion

if __name__ == "__main__":
    print(puzzle_1(input_str))
    print(puzzle_2(input_str))