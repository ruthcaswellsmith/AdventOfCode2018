from utils import read_file
from typing import List

PATTERN_LEN = 5
HALF = PATTERN_LEN//2

class Pots:
    def __init__(self, data: List[str]):
        state = data[0].split(' ')[2]
        self.pots = set()
        for i, p in enumerate(state):
            if p == '#':
                self.pots.add(i)
        self.generations = [self.pots]
        data = data[2:]
        self.to_plant = set()
        for line in data:
            pts = line.split(' => ')
            if pts[1].strip() == '#':
                self.to_plant.add(pts[0])

    def next_generation(self):
        left, right = min([p for p in self.pots]), max([p for p in self.pots])
        next_gen = set()
        for i in range(left-HALF, right+HALF+1):
            substr = ''
            for j in range(-2, 3):
                substr += '#' if i+j in self.pots else '.'
            if substr in self.to_plant:
                next_gen.add(i)
        self.generations.append(next_gen)
        self.pots = next_gen


if __name__ == '__main__':
    filename = 'input/Day12.txt'
    data = read_file(filename)

    pots = Pots(data)
    for i in range(20):
        pots.next_generation()

    print(f'The answer to Part 1 is {sum([p for p in pots.pots])}')
