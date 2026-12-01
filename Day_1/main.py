#!/usr/bin/env python3
from pathlib import Path
from collections import Counter

input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    text = f.read()


list_str = text.split()
count_dict = Counter(list_str)
res = sorted(count_dict, key=count_dict.get, reverse=True)
list_int = list(map(int,res))

print(list_int[0]*list_int[1]*list_int[2])
print(list_int[len(list_int)-3]*list_int[len(list_int)-1]*list_int[len(list_int)-2])