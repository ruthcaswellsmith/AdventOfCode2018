from typing import Dict, List

from utils import read_file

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

    def move_until_crash(self) -> tuple:
        tick = 0
        while True:
            tick += 1
            cart_positions = set()
            for c in self.carts:
                c.move(self.map)
                if c.position in cart_positions:
                    return int(c.position.real), int(c.position.imag)
                else:
                    cart_positions.add(c.position)

class Cart:
    def __init__(self, pos: complex, direction: complex):
        self.position = pos
        self.direction = direction
        self.last_turn = 1j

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
    crash = tracks.move_until_crash()



    print(f'The answer to Part 1 is {crash}')

