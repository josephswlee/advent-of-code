"""
https://adventofcode.com/2026/day/1

--- Day 1: Dusty Shed ---
"""

import argparse

parser = argparse.ArgumentParser(description="Pass in the input text file")

parser.add_argument("--file", type=str, help="input.txt for the day 1 of advent of code")

args = parser.parse_args()

lines = []

with open(args.file, 'r') as file:
    for line in file:
        lines.append(line.strip())

# Part 1 Answer

from collections import Counter

id_counter = Counter(lines)

answer = id_counter.most_common(3)

def return_answer():
    ans = 1
    for element in answer:
        ans *= int(element[0])
    print(ans)

return_answer()

# Part 2 Answer

ans2 = 1
for i, v in enumerate(id_counter.most_common()[-3:]):
    ans2 *= int(v[0])

print(ans2)