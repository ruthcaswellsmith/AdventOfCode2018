from utils import read_file
from typing import List

import re
import numpy as np
import matplotlib.pyplot as plt


def process_data(data: List[str]):
    nums = np.array([list(map(int, re.findall(r'-?\d+', line))) for line in data])
    return nums[:, :2], nums[:, 2:]

def get_area(loc) -> int:
    min_x, min_y = loc.min(axis=0)
    max_x, max_y = loc.max(axis=0)
    return (max_y - min_y) * (max_x - min_x)

if __name__ == '__main__':
    filename = 'input/Day10.txt'
    data = read_file(filename)

    loc, vel = process_data(data)
    area = get_area(loc)
    new_area = float('inf')
    t = 0
    while area < new_area:
        new_area = area
        t += 1
        loc += vel
        min_x, min_y = loc.min(axis=0)
        max_x, max_y = loc.max(axis=0)
        area = (max_y - min_y) * (max_x - min_x)
    loc -= vel

    center = np.median(loc, axis=0)
    far = np.abs(loc - center).max(axis=1) > 200

    plt.scatter(loc[:, 0], loc[:, 1], s=20)
    plt.gca().invert_yaxis()
    plt.gca().set_aspect('equal')
    plt.show()

    print(f'The answer to Part 2 is {t-1}')
