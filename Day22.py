from utils import read_file, Part
from typing import List, Union
from dataclasses import dataclass
import numpy as np
import networkx as nx


NUM1 = 16807
NUM2 = 48271
NUM3 = 20183
SWITCH = 7

TOOLS = {
    0: ['T', 'CG'],
    1: ['CG', None],
    2: ['T', None]
}

def add(a: tuple, b: tuple) -> tuple:
    return tuple(x + y for x, y in zip(a, b))

@dataclass(frozen=True)
class Node:
    pos: tuple
    region_type: int
    tool: Union[str, None]

    def opposite_tool(self):
        return [tool for tool in TOOLS[self.region_type] if tool != self.tool][0]

class Cave:
    def __init__(self, data: List[str], part: Part):
        self.depth = int(data[0].split(' ')[1])
        self.target = tuple([int(c) for c in data[1].split(' ')[1].split(',')])
        self.shape = (self.target[0] + 1, self.target[1] + 1) if part == Part.PT1 else (100, 1000)
        self.geologic = np.zeros(self.shape)
        self.erosion = np.zeros(self.shape)
        self.type = np.zeros(self.shape)
        self.start = Node((0, 0), self.type[0, 0], 'T')
        self.g = nx.Graph()

    def calculate_type(self):
        for i in range(self.shape[0]):
            for j in range(self.shape[1]):
                if (i, j) == (0, 0) or (i, j) == self.target:
                    self.geologic[i, j] = 0
                elif j == 0:
                    self.geologic[i, j] = i * NUM1
                elif i == 0:
                    self.geologic[i, j] = j * NUM2
                else:
                    self.geologic[i, j] = self.erosion[i-1, j] * self.erosion[i, j-1]
                self.erosion[i, j] = (self.geologic[i, j] + self.depth) % NUM3
        self.type = (self.erosion % 3).astype(int)

    def is_off_grid(self, pos: tuple):
        return (pos[0] >= self.shape[0] or pos[0] < 0 or
                        pos[1] >= self.shape[1]) or pos[1] < 0

    def build_graph(self):
        # add nodes
        for i in range(self.shape[0]):
            for j in range(self.shape[1]):
                region_type = self.type[i, j]
                for tool in TOOLS[region_type]:
                    self.g.add_node(Node((i, j), region_type, tool))

        # add edges
        for node in self.g.nodes:
            new_node = Node(node.pos, node.region_type, node.opposite_tool())
            if new_node in self.g:
                self.g.add_edge(node, new_node, weight=SWITCH)
            else:
                raise ValueError('Opposite Tool node not found!')

            for delta in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                new_pos = add(node.pos, delta)
                if self.is_off_grid(new_pos):
                    continue
                new_type = int(self.type[new_pos])
                new_node = Node(new_pos, new_type, node.tool)
                if new_node in self.g:
                    self.g.add_edge(node, new_node, weight=1)


    def get_shortest_path(self):
        return nx.shortest_path_length(
            self.g,
            self.start,
            Node(self.target, self.type[self.target], 'T'),
            weight='weight'
        )

if __name__ == '__main__':
    filename = 'input/Day22.txt'
    data = read_file(filename)

    cave = Cave(data, Part.PT1)
    cave.calculate_type()
    print(f'The answer to Part 1 is {np.sum(cave.type)}')

    cave = Cave(data, Part.PT2)
    cave.calculate_type()
    cave.build_graph()
    print(f'The answer to Part 2 is {cave.get_shortest_path()}')
