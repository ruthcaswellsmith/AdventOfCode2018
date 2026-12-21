from utils import read_file
from typing import List, Dict

import numpy as np
from collections import defaultdict

DIFF = 32

if __name__ == '__main__':
    filename = 'input/Day5.txt'
    data = read_file(filename)

    polymer = data[0]
    stack = [polymer[-1]]
    polymer = polymer[:-1]
    while polymer:
        last_char = stack.pop()
        if abs(ord(polymer[-1]) - ord(last_char)) != DIFF:
            stack.append(last_char)
            stack.append(polymer[-1])
        polymer = polymer[:-1]
    new_polymer = ""
    while stack:
        new_polymer += stack.pop()

    print(f"The answer to part 1 is {len(new_polymer)}")

    # sleepiest_guard = max(sleep_per_min, key=lambda g: sleep_per_min[g].max())
    # print(f"The answer to part 2 is {sleepiest_guard * sleepiest_min[sleepiest_guard]}")
