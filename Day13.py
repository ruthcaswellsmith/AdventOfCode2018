from typing import Dict, List

from utils import read_file,Part
from collections import Counter

DIRS_TO_MAP = {'v': '|', '^': '|', '>': '-', '<': '-'}
DIRECTIONS = {'v': 1j, '^': -1j, '>': 1, '<': -1}
NEXT_TURN = {-1j: 1, 1: 1j, 1j: -1j}

class Tracks:
    def __init__(self, data: List[str]):
        self.map = {}
        self.carts = []
        for y, line in enumerate(data):
            for x, c in enumerate(line):
                if c == " ":
                    continue
                if c in DIRS_TO_MAP:
                    self.carts.append(Cart(x + y*1j, DIRECTIONS[c]))
                    self.map[x + y*1j] = DIRS_TO_MAP[c]
                else:
                    self.map[x + y*1j] = c

    def move_carts(self, part: Part) -> tuple:
        while True:
            for c in sorted(self.carts, key=lambda cart: (cart.position.imag, cart.position.real)):
                if not c.crashed:
                    c.move(self.map)

                counts = Counter([c.position for c in self.carts if not c.crashed])
                dupes = [x for x, n in counts.items() if n > 1]
                if len(dupes) > 0:
                    for d in dupes:
                        if part == Part.PT1:
                            return int(d.real), int(d.imag)
                    for cart in self.carts:
                        if cart.position in dupes:
                            cart.crashed = True
            self.carts = [cart for cart in self.carts if not cart.crashed]
            if len(self.carts) == 1:
                return int(self.carts[0].position.real), int(self.carts[0].position.imag)


class Cart:
    def __init__(self, pos: complex, direction: complex):
        self.position = pos
        self.direction = direction
        self.last_turn = 1j
        self.crashed = False

    def move(self, map: Dict):
        self.position += self.direction
        if map[self.position] == '+':
            turn = NEXT_TURN[self.last_turn]
            self.last_turn = turn
            self.direction *= turn
        elif map[self.position] == '/':
            self.direction *= -1j if self.direction.imag == 0 else 1j
        elif map[self.position] == '\\':
            self.direction *= 1j if self.direction.imag == 0 else -1j
        else:
            pass


if __name__ == '__main__':
    filename = 'input/Day13.txt'
    data = read_file(filename)

    tracks = Tracks(data)
    crash = tracks.move_carts(Part.PT1)
    print(f'The answer to Part 1 is {crash}')

    tracks = Tracks(data)
    final_cart = tracks.move_carts(Part.PT2)
    print(f'The answer to Part 2 is {final_cart}')
