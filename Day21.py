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
    filename = 'input/Day21.txt'
    data = read_file(filename)

    device = NewDevice()
    device.ip_register = int(data[0].split(' ')[1])
    device.load_background_process(data[1:])
    device.registers = 6*[0]
    while device.ip < len(device.instructions):
        device.registers[device.ip_register] = device.ip
        inst = device.instructions[device.ip]
        if inst.op_name == 'eqrr' and inst.a == 5 and inst.b == 0 and inst.c == 2:
            break
        device.operate(device.operators[inst.op_name], inst.a, inst.b, inst.c)
        device.ip = device.registers[device.ip_register]
        device.ip += 1
    print(f'The answer to Part 1 is {device.registers[5]}')

    # Find when register 5 starts repeating
    device = NewDevice()
    device.ip_register = int(data[0].split(' ')[1])
    device.load_background_process(data[1:])
    device.registers = 6*[0]
    register5, last_register5 = set(), 0
    while device.ip < len(device.instructions):
        device.registers[device.ip_register] = device.ip
        inst = device.instructions[device.ip]
        if inst.op_name == 'eqrr' and inst.a == 5 and inst.b == 0 and inst.c == 2:
            if device.registers[5] in register5:
                break
            register5.add(device.registers[5])
            last_register5 = device.registers[5]
        device.operate(device.operators[inst.op_name], inst.a, inst.b, inst.c)
        device.ip = device.registers[device.ip_register]
        device.ip += 1
    print(f'The answer to Part 2 is {last_register5}')
