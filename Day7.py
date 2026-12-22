from utils import read_file
from typing import List, Dict

import heapq

from collections import defaultdict

NUM_WORKERS = 5
STEP_TIME = 60
DIFF = 64 - STEP_TIME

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

def process_part1(steps: Dict, prereqs: Dict, start: set) -> str:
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
    return "".join(ordered_steps)

def process_part2(steps: Dict, prereqs: Dict, start: set) -> int:
    heap, ordered_steps, next_steps, workers = [], [], set(), NUM_WORKERS*[(None, 0)]
    for s in start:
        heapq.heappush(heap, s)

    time_elapsed = 0
    while heap or not all(time==0 for task, time in workers):
        # Decrement task's remaining time and see if any workers are done
        for w, (task, time) in enumerate(workers):
            if time > 0:
                workers[w] = (task, time-1)
                if workers[w][1] == 0:
                    # this task is done.  Put next steps
                    ordered_steps.append(task)
                    workers[w] = (None, 0)
                    if task in steps:
                        next_steps = next_steps.union(set(steps[task]))
                    kept = []
                    for s in next_steps:
                        if all(ch in ordered_steps for ch in prereqs[s]):
                            heapq.heappush(heap, s)
                        else:
                            kept.append(s)
                    next_steps = set(kept)
        while heap and any(time==0 for task, time in workers):
            # Pop off the heap as long as we have a worker available
            worker = next((i for i, (task, time) in enumerate(workers) if time == 0), None)
            step = heapq.heappop(heap)
            workers[worker] = (step, ord(step) - DIFF)
        time_elapsed += 1
    return time_elapsed - 1

if __name__ == '__main__':
    filename = 'input/Day7.txt'
    data = read_file(filename)

    steps, prereqs, start = process_data(data)
    print(f'The answer to Part 1 is {process_part1(steps, prereqs, start)}')

    time_elapsed = process_part2(steps, prereqs, start)
    print(f'The answer to Part 2 is {time_elapsed}')
