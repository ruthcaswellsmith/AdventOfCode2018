from utils import read_file
from typing import List

import heapq

from collections import defaultdict

def process_data(data: List[str]):
    steps = defaultdict(list)
    prereqs = defaultdict(list)
    for line in data:
        pts = line.split(' ')
        steps[pts[1]].append(pts[7])
        prereqs[pts[7]].append(pts[1])

    start = set()
    for k in steps.keys():
        start.add(k)
    for v in steps.values():
        for item in v:
            try:
                start.remove(item)
            except KeyError:
                pass
    return steps, prereqs, start


if __name__ == '__main__':
    filename = 'input/Day7.txt'
    data = read_file(filename)

    steps, prereqs, start = process_data(data)

    heap, ordered_steps, next_steps = [], [], set()
    for s in start:
        heapq.heappush(heap, s)

    while heap:
        step = heapq.heappop(heap)
        ordered_steps.append(step)
        if step in steps:
            next_steps = next_steps.union(set(steps[step]))
        kept = []
        for s in next_steps:
            if all(ch in ordered_steps for ch in prereqs[s]):
                heapq.heappush(heap, s)
            else:
                kept.append(s)
        next_steps = set(kept)
    print(f'The answer to Part 1 is {"".join(ordered_steps)}')


    # print(f'The answer to Part 1 is {highest_count}')
    #
    # size_of_region = len([k for k, v in all_points.items() if sum(v.values()) < TOTAL])
    # print(f'The answer to Part 2 is {size_of_region}')
