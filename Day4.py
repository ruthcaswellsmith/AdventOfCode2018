from utils import read_file
from typing import List, Dict

import numpy as np
from collections import defaultdict

def process_data(data: List[str]) -> List:
    info = []
    for line in data:
        pts = line.split('] ')
        date, time = pts[0].strip('[').split(' ')
        hour, min = [s for s in time.split(':')]
        text = pts[1]
        info.append((date, hour, min, text))
    return sorted(info, key=lambda x: x[0]+ x[1]+x[2])

def process_start_and_end_times(times: List[tuple]) -> List:
    minutes = 60 * [False]
    for s, e in times:
        for i in range(s, e):
            minutes[i] = True
    return minutes

def get_sleep_times(info: List) -> Dict:
    sleep_times = defaultdict(list)
    guard, start, end, times = None, None, None, None
    while info:
        line = info[0]
        text = line[3]
        if "Guard" in text:
            if times:
                sleep_times[guard].append(process_start_and_end_times(times))
            guard = int(text.split(" ")[1].strip('#'))
            start, end, times = None, None, []
        elif "falls asleep" in text:
            day = line[0]
            start = int(line[2])
        elif "wakes up" in text:
            end = int(line[2])
            times.append((start, end))
        info = info[1:]

    if times:
        sleep_times[guard].append(process_start_and_end_times(times))

    for key, val in sleep_times.items():
        sleep_times[key] = np.array(val)

    return sleep_times

def get_stats(sleep_times: Dict):
    sleep_per_min, sleepiest_min_per_guard = {}, {}
    for g, v in sleep_times.items():
        sleep_per_min[g] = sleep_times[g].sum(axis=0)
        sleepiest_min_per_guard[g] = sleep_per_min[g].argmax()
    return sleep_per_min, sleepiest_min_per_guard

if __name__ == '__main__':
    filename = 'input/Day4.txt'
    data = read_file(filename)

    info = process_data(data)
    sleep_times = get_sleep_times(info)
    sleep_per_min, sleepiest_min = get_stats(sleep_times)

    total_sleep_time = {g: sum(sum(v)) for g, v in sleep_times.items()}
    sleepiest_guard = max(total_sleep_time, key=total_sleep_time.get)
    print(f"The answer to part 1 is {sleepiest_guard * sleepiest_min[sleepiest_guard]}")

    sleepiest_guard = max(sleep_per_min, key=lambda g: sleep_per_min[g].max())
    print(f"The answer to part 2 is {sleepiest_guard * sleepiest_min[sleepiest_guard]}")
