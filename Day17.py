from typing import List
from utils import read_file
import sys
import numpy as np

sys.setrecursionlimit(10_000)

class Spring:
    def __init__(self, data: List[str]):
        self.source = (500, 0)
        self.traversed = set()
        self.settled = set()
        self.clay = set()
        for line in data:
            pts = line.strip().split(', ')
            if pts[0].startswith('x='):
                x = int(pts[0].strip('x='))
                y1, y2 = [int(c) for c in pts[1].strip('y=').split('..')]
                for j in range(y1, y2+1):
                    self.clay.add((x, j))
            else:
                y = int(pts[0].strip('y='))
                x1, x2 = [int(c) for c in pts[1].strip('x=').split('..')]
                for i in range(x1, x2+1):
                    self.clay.add((i, y))
        self.x_min, self.x_max = min([s[0] for s in self.clay]), max([s[0] for s in self.clay])
        self.y_min, self.y_max = min([s[1] for s in self.clay]), max([s[1] for s in self.clay])

    @property
    def reached(self):
        return [p for p in self.settled | self.traversed if self.y_min <= p[1] <= self.y_max]

    def is_solid(self, pos: tuple):
        return True if pos in self.clay or pos in self.settled else False

    def left(self, pos: tuple):
        return (pos[0]-1, pos[1])

    def right(self, pos: tuple):
        return (pos[0]+1, pos[1])

    def below(self, pos: tuple):
        return (pos[0], pos[1]+1)

    def flow_down(self, pos: tuple):
        if pos[1] > self.y_max:
            return

        left, right = None, None
        self.traversed.add(pos)

        # try to flow downwards
        if not self.is_solid(self.below(pos)) and not self.below(pos) in self.traversed:
            self.flow_down((pos[0], pos[1]+1))
        if not self.is_solid(self.below(pos)):
            return

        # there is something solid beneath, so try to flow left
        new_pos = pos
        while True:
            if self.left(new_pos) not in self.clay:
                new_pos = self.left(new_pos)
                self.traversed.add(new_pos)
            else:
                break
            if not self.is_solid(self.below(new_pos)) and not self.below(new_pos) in self.traversed:
                self.flow_down(self.below(new_pos))
            if not self.is_solid(self.below(new_pos)):
                break
        if self.is_solid(self.below(new_pos)):
            # we stopped at a wall
            left = new_pos[0]

        # flow right
        new_pos = pos
        while True:
            if self.right(new_pos) not in self.clay:
                new_pos = self.right(new_pos)
                self.traversed.add(new_pos)
            else:
                break
            if not self.is_solid(self.below(new_pos)) and not self.below(new_pos) in self.traversed:
                self.flow_down(self.below(new_pos))
            if not self.is_solid(self.below(new_pos)):
                break
        if self.is_solid(self.below(new_pos)):
            # we stopped at a wall
            right = new_pos[0]

        if left is not None and right is not None:
            # turn all these tiles between to settle
            for x in range(left, right + 1):
                self.traversed.remove((x, pos[1]))
                self.settled.add((x, pos[1]))

    def visualize(self):
        arrays = []
        for i in range(self.x_max+1):
            arrays.append((self.y_max+1)*['.'])
        grid = np.array(arrays)
        for pos in self.clay:
            grid[pos] = '#'
        for pos in self.traversed:
            grid[pos] = '|'
        for pos in self.settled:
            grid[pos] = '~'

        return grid

if __name__ == '__main__':
    filename = 'input/Day17.txt'
    data = read_file(filename)

    spring = Spring(data)
    spring.flow_down(spring.source)
    grid = spring.visualize()
    print(f'The answer to Part 1 is {len(spring.reached)}')

    print(f'The answer to Part 1 is {len(spring.settled)}')
