from utils import read_file
from typing import List
from itertools import combinations
from math import prod

from Day16 import Device

class Instruction:
    def __init__(self, line: str):
        pts = line.split(' ')
        self.op_name = pts[0]
        self.a = int(pts[1])
        self.b = int(pts[2])
        self.c = int(pts[3])

class NewDevice(Device):
    def __init__(self):
        super().__init__()
        self.ip = 0
        self.ip_register = None
        self.instructions = []

    def load_background_process(self, data: List[str]):
        self.instructions = [Instruction(line) for line in data]

if __name__ == '__main__':
    filename = 'input/Day19.txt'
    data = read_file(filename)

    device = NewDevice()
    device.ip_register = int(data[0].split(' ')[1])
    device.load_background_process(data[1:])
    device.registers = 6*[0]
    while device.ip < len(device.instructions):
        device.registers[device.ip_register] = device.ip
        inst = device.instructions[device.ip]
        device.operate(device.operators[inst.op_name], inst.a, inst.b, inst.c)
        device.ip = device.registers[device.ip_register]
        device.ip += 1
    print(f'The answer to Part 1 is {device.registers[0]}')

    device = NewDevice()
    device.ip_register = int(data[0].split(' ')[1])
    device.load_background_process(data[1:])
    device.registers = 6*[0]
    device.registers[0] = 1
    count = 0
    while count < 2000:
        count += 1
        device.registers[device.ip_register] = device.ip
        inst = device.instructions[device.ip]
        device.operate(device.operators[inst.op_name], inst.a, inst.b, inst.c)
        device.ip = device.registers[device.ip_register]
        print(device.registers)
        device.ip += 1

    # This is cycling through an inner loop based on equality with a big number.
    # The big number is 10551309. We're going to take all factors of this. The end result of
    # register 1 will be sum of all of its factors. Prime factorization is 3, 41, 109, 787
    # So there are 16 factors. I did not figure this one out on my own!

    primes = [3, 41, 109, 787]
    divisors = [prod(c) for r in range(len(primes) + 1)
                for c in combinations(primes, r)]
    print(f'The answer to Part 2 is {sum(divisors)}')
