from typing import List

import re
import numpy as np
import matplotlib.pyplot as plt

def calculate_power(pos: tuple, serial: int) -> int:
    rack_id = pos[0] + 10
    power = rack_id * pos[1]
    power += serial
    power *= rack_id
    if len(str(power)) >= 3:
        power = int(str(power)[-3]) - 5
    else:
        power = -5
    return power


if __name__ == '__main__':

    results = []
    grid = np.zeros((300, 300))
    for x in range(1, 299):
        for y in range(1, 299):
            grid[(y, x)] = calculate_power((y, x), 1955)
    # Add shifted arrays to get the sum for each 3x3 square
    sums = sum(grid[dr:dr + grid.shape[0] - 2, dc:dc + grid.shape[1] - 2]
               for dr in range(3) for dc in range(3))
    r, c = np.unravel_index(sums.argmax(), sums.shape)
    print(f'The answer to Part 1 is {(int(r), int(c))}')
