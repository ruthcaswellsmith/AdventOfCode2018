from typing import List
from utils import read_file

class Sample:
    def __init__(self, device: Device, data: List[str]):
        self.device = device
        self.before = eval(data[0].split(': ')[1])
        self.instructions = [int(c) for c in data[1].split(' ')]
        self.after = eval(data[2].split(': ')[1])
        self.possibilities = set()

    def evaluate(self):
        for op_name, op in self.device.operators.items():
            self.device.registers = self.before.copy()
            self.device.operate(op, self.instructions[1], self.instructions[2], self.instructions[3])
            if self.device.registers == self.after:
                self.possibilities.add(op_name)
        op_num = self.instructions[0]
        if op_num in self.device.op_codes:
            self.device.op_codes[op_num] &= self.possibilities
        else:
            self.device.op_codes[op_num] = self.possibilities.copy()

class Device:
    def __init__(self):
        self.registers = 4*[0]
        self.operators = {
            'addr': self.addr, 'addi': self.addi,
            'mulr': self.mulr, 'muli': self.muli,
            'banr': self.banr, 'bani': self.bani,
            'borr': self.borr, 'bori': self.bori,
            'setr': self.setr, 'seti': self.seti,
            'gtir': self.gtir, 'gtri': self.gtri, 'gtrr': self.gtrr,
            'eqir': self.eqir, 'eqri': self.eqri, 'eqrr': self.eqrr
        }
        self.samples = []
        self.op_codes = {}
        self.program = None

    def operate(self, op, a: int, b: int, c: int):
        return op(a, b, c)

    def addr(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] + self.registers[b]

    def addi(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] + b

    def mulr(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] * self.registers[b]

    def muli(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] * b

    def banr(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] & self.registers[b]

    def bani(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] & b

    def borr(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] | self.registers[b]

    def bori(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a] | b

    def setr(self, a:int, b: int, c: int):
        self.registers[c] = self.registers[a]

    def seti(self, a:int, b: int, c: int):
        self.registers[c] = a

    def gtir(self, a:int, b: int, c: int):
        self.registers[c] = 1 if a > self.registers[b] else 0

    def gtri(self, a:int, b: int, c: int):
        self.registers[c] = 1 if self.registers[a] > b else 0

    def gtrr(self, a:int, b: int, c: int):
        self.registers[c] = 1 if self.registers[a] > self.registers[b] else 0

    def eqir(self, a:int, b: int, c: int):
        self.registers[c] = 1 if a == self.registers[b] else 0

    def eqri(self, a:int, b: int, c: int):
        self.registers[c] = 1 if self.registers[a] == b else 0

    def eqrr(self, a:int, b: int, c: int):
        self.registers[c] = 1 if self.registers[a] == self.registers[b] else 0

    def process_data(self, data: List[str]):
        while len(data) > 4 and data[0] != "":
            self.samples.append(Sample(self, data[:3]))
            data = data[4:]
        if data[0] != "":
            self.samples.append(Sample(self, data[:3]))

        while data[0] == "":
            data = data[1:]
        self.program = [[int(c) for c in line.split(' ')] for line in data]


    def evaluates_samples(self):
        for sample in self.samples:
            sample.evaluate()

    def deduce_opnums(self):
        all_known = False
        while not all_known:
            known = [k for k, v in self.op_codes.items() if len(v) == 1]
            for op_num in known:
                op_name = next(iter(self.op_codes[op_num]))
                for k, v in self.op_codes.items():
                    if op_name in v and k != op_num:
                        v.remove(op_name)
            all_known = all([len(v)==1 for v in self.op_codes.values()])

    def run_program(self):
        self.registers = 4 * [0]
        for line in self.program:
            self.operate(self.operators[next(iter(self.op_codes[line[0]]))],
                         line[1], line[2], line[3])

if __name__ == '__main__':
    filename = 'input/Day16.txt'
    data = read_file(filename)

    device = Device()
    device.process_data(data)
    device.evaluates_samples()

    print(f'The answer to Part 1 is {len([s for s in device.samples if len(s.possibilities)>=3])}')

    device.deduce_opnums()
    device.run_program()
    print(f'The answer to Part 2 is {device.registers[0]}')
