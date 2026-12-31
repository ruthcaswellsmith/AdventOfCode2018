from utils import read_file
from typing import List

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
