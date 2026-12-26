from utils import read_file
from typing import List

PATTERN_LEN = 5
HALF = PATTERN_LEN//2

# This is difference bewteen each generation after pattern has settled out
DIFF = 81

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

    def display(self):
        strings = []
        for g in self.generations:
            string = ''
            min_p, max_p = min(g), max(g)
            for i in range(min_p):
                string += '.'
            for j in range(min_p, max_p + 1):
                string += '#' if j in g else '.'
            strings.append(string)
        print(strings)

if __name__ == '__main__':
    filename = 'input/Day12.txt'
    data = read_file(filename)

    pots = Pots(data)
    for i in range(20):
        pots.next_generation()

    print(f'The answer to Part 1 is {sum([p for p in pots.pots])}')

    pots = Pots(data)
    for i in range(500):
        pots.next_generation()

    total = sum(pots.generations[-1])
    print(f'The answer to Part 2 is {(50_000_000_000 - 500) * DIFF + total}')
