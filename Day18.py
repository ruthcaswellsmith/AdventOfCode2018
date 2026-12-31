from utils import read_file
from typing import List

import numpy as np

BIG = 1_000_000_000

def sum_surrounding(grid, max_x, max_y):
    return np.sum([
        grid[0:max_x-2, 0:max_y-2],
        grid[0:max_x - 2, 1:max_y - 1],
        grid[0:max_x - 2, 2:max_y],
        grid[1:max_x - 1, 0:max_y - 2],
        grid[1:max_x - 1, 2:max_y],
        grid[2:max_x, 0:max_y - 2],
        grid[2:max_x, 1:max_y - 1],
        grid[2:max_x, 2:max_y]
    ], axis=0)

class LumberArea:
    def __init__(self, data: List[str]):
        self.grid = np.array([[c for c in line] for line in data])

    def change(self):
        padded_grid = np.pad(self.grid, 1, constant_values='.')
        max_x, max_y = padded_grid.shape
        tree_counts = sum_surrounding(padded_grid == '|', max_x, max_y)
        lumber_counts = sum_surrounding(padded_grid == '#', max_x, max_y)

        new_grid = self.grid.copy()
        new_grid[(self.grid == '.') & (tree_counts >= 3)] = '|'
        new_grid[(self.grid == '|') & (lumber_counts >= 3)] = '#'
        new_grid[(self.grid == '#') & ((lumber_counts < 1) | (tree_counts <1))] = '.'

        self.grid = new_grid.copy()

    def find_wanted(self):
        memory, minutes, memory_minutes = set(), 0, {}
        while lumber_area.grid.tobytes() not in memory:
            memory.add(lumber_area.grid.tobytes())
            memory_minutes[lumber_area.grid.tobytes()] = minutes
            lumber_area.change()
            minutes += 1
        beginning = memory_minutes[lumber_area.grid.tobytes()]
        repeat_length = minutes - memory_minutes[lumber_area.grid.tobytes()]
        num_repeats = (BIG - beginning) // repeat_length
        end = BIG - num_repeats * repeat_length - beginning
        return beginning + end


if __name__ == '__main__':
    filename = 'input/Day18.txt'
    data = read_file(filename)


    lumber_area = LumberArea(data)
    for minute in range(10):
        lumber_area.change()

    print(f'The answer to Part 1 is {np.sum(lumber_area.grid=='#') * np.sum(lumber_area.grid=='|')}')

    lumber_area = LumberArea(data)
    wanted = lumber_area.find_wanted()

    lumber_area = LumberArea(data)
    for minute in range(wanted):
        lumber_area.change()

    print(f'The answer to Part 2 is {np.sum(lumber_area.grid == '#') * np.sum(lumber_area.grid == '|')}')
