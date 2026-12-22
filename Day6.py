from utils import read_file
from typing import List, Dict, Union

from collections import Counter

TOTAL = 10_000

def get_all_points(points: List[tuple]) -> Dict:
    min_row, max_row = min([p[0] for p in points]), max([p[0] for p in points])
    min_col, max_col = min([p[1] for p in points]), max([p[1] for p in points])

    all_points = {}
    for row in range(min_row, max_row+1):
        for col in range(min_col, max_col+1):
            all_points[(row, col)] = {}
            for point in points:
                all_points[(row, col)][point] = abs(point[0] - row) + abs(point[1] - col)
    return all_points

def get_closest_point(all_points: Dict) -> Dict:
    closest_point = {}
    for point, v in all_points.items():
        closest_point[point] = unique_min_key(v)
    return closest_point

def unique_min_key(d: Dict) -> Union[tuple, None]:
    m = min(d.values())
    keys = [k for k, v in d.items() if v == m]
    return keys[0] if len(keys) == 1 else None

if __name__ == '__main__':
    filename = 'input/Day6.txt'
    data = read_file(filename)

    points = [tuple([int(c) for c in line.split(', ')]) for line in data]

    all_points = get_all_points(points)
    closest_point = get_closest_point(all_points)
    highest_count = Counter(closest_point.values()).most_common(1)[0][1]

    print(f'The answer to Part 1 is {highest_count}')

    size_of_region = len([k for k, v in all_points.items() if sum(v.values()) < TOTAL])
    print(f'The answer to Part 2 is {size_of_region}')
