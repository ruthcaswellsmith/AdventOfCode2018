from utils import read_file

import numpy as np

def claim_has_overlap(c: Claim, grid) -> bool:
    for row in range(c.offsets[0], c.offsets[0] + c.dimensions[0]):
        for col in range(c.offsets[1], c.offsets[1] + c.dimensions[1]):
            if grid[(row, col)] > 1:
                return True
    return False

class Claim:
    def __init__(self, line: str):
        pts = line.split('@')[1].strip().split(":")
        self.offsets = tuple([int(c) for c in pts[0].strip().split(',')])
        self.dimensions = tuple([int(c) for c in pts[1].strip().split('x')])

    def update_grid(self, grid):
        for row in range(self.offsets[0], self.offsets[0] + self.dimensions[0]):
            for col in range(self.offsets[1], self.offsets[1] + self.dimensions[1]):
                grid[(row, col)] += 1
        return grid

if __name__ == '__main__':
    filename = 'input/Day3.txt'
    data = read_file(filename)

    claims = [Claim(line) for line in data]
    grid = np.zeros((max([c.offsets[0] + c.dimensions[0] for c in claims]), \
                     max([c.offsets[1] + c.dimensions[1] for c in claims])))

    for c in claims:
        grid = c.update_grid(grid)

    print(f"The answer to part 1 is {np.sum(grid>1)}")

    for claim_id, c in enumerate(claims, 1):
        if not claim_has_overlap(c, grid):
            break

    print(f"The answer to part 2 is {claim_id}")
