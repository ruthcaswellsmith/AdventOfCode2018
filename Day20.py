from utils import read_file
import networkx as nx

deltas = {
    'N': (-1, 0),
    'E': (0, 1),
    'W': (0, -1),
    'S': (1, 0)
}

def add(a: tuple, b: tuple) -> tuple:
    return tuple(x + y for x, y in zip(a, b))


class Map:
    def __init__(self, line: str):
        self.paths = line[1:]
        self.g = nx.Graph()
        self.start = (0, 0)
        self.pos = self.start
        self.g.add_node(self.pos)

    def build_map(self):
        stack = []
        while self.paths != '$':
            char = self.paths[0]
            if char in 'NEWS':
                self.add_room(char)
            elif char == '(':
                stack.append(self.pos)
            elif char == '|':
                self.pos = stack[-1]
            elif char == ')':
                stack.pop()
            self.paths = self.paths[1:]

    def add_room(self, char):
        new_pos = add(self.pos, deltas[char])
        self.g.add_node(new_pos)
        self.g.add_edge(self.pos, new_pos)
        self.pos = new_pos

    def get_shortest_paths(self):
        return nx.shortest_path_length(self.g, self.start)

if __name__ == '__main__':
    filename = 'input/Day20.txt'
    data = read_file(filename)

    map = Map(data[0])
    map.build_map()
    shortest_paths = map.get_shortest_paths()

    print(f'The answer to Part 1 is {max([v for v in shortest_paths.values()])}')

    print(f'The answer to Part 2 is {len([k for k, v in shortest_paths.items() if v>=1000])}')
