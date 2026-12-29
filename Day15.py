from typing import List
import networkx as nx

from utils import read_file, Part

class Unit:
    def __init__(self, unit_type: str, part: Part, attack_power=None):
        self.unit_type = unit_type
        self.power = 200
        self.attack_power = 3
        if part == Part.PT2 and unit_type == 'E':
            self.attack_power = attack_power

    @property
    def enemy(self):
        return 'E' if self.unit_type == 'G' else 'G'

class Caves:
    def __init__(self, data: List[str], part: Part, attack_power=None):
        self.g = nx.grid_2d_graph(len(data), len(data[0]))
        self.units = {}
        for i in range(len(data)):
            for j in range(len(data[0])):
                if data[i][j] == '#':
                    self.g.remove_node((i, j))
                elif data[i][j] in ['G', 'E']:
                    self.units[(i, j)] = Unit(data[i][j], part, attack_power)
        self.rounds = 0

    @property
    def score(self):
        return sum([u.power for u in self.units.values()])

    @property
    def combat_over(self):
        return True if len({u.unit_type for u in self.units.values()}) == 1 else False

    def get_ordered_units(self) -> List[tuple]:
        return sorted(self.units.items())

    def is_open(self, node: tuple) -> bool:
        return node not in self.units.keys()

    def open_subgraph(self, node: tuple):
        return self.g.subgraph([n for n in self.g.nodes if self.is_open(n)] + [node])

    def get_in_range_and_open(self, node):
        in_range = {m for n in self.units.keys() for m in self.g.neighbors(n) if \
                    self.units[n].unit_type == self.units[node].enemy}
        if node in in_range:
            # already next to an enemy
            return []
        return [n for n in in_range if self.is_open(n)]

    def get_reachable(self, node, in_range_and_open):
        return [n for n in in_range_and_open if nx.has_path(self.open_subgraph(node), node, n)]

    def get_distances(self, node, reachable):
        distances = [nx.shortest_path_length(self.open_subgraph(node), node, n) for n in reachable]
        return distances

    def choose_target_to_approach(self, node: tuple):
        in_range_and_open = self.get_in_range_and_open(node)
        if not in_range_and_open:
            return None, 0

        reachable = self.get_reachable(node, in_range_and_open)
        if not reachable:
            return None, 0

        distances = self.get_distances(node, reachable)
        m = min(distances)
        nearest = sorted([reachable[i] for i, d in enumerate(distances) if d == m])[0]

        return nearest, m

    def choose_step(self, node, target, distance):
        min_dist_neighbors = []
        for neighbor in nx.neighbors(self.g, node):
            if self.is_open(neighbor):
                if nx.shortest_path_length(self.open_subgraph(node), neighbor, target) == distance -1:
                    min_dist_neighbors.append(neighbor)
        return sorted(min_dist_neighbors)[0] if min_dist_neighbors else None

    def move(self, node, next_step):
        unit = caves.units[node]
        del caves.units[node]
        caves.units[next_step] = unit

    def choose_target_to_attack(self, node):
        possibilities_to_attack = []
        for neighbor in nx.neighbors(caves.g, node):
            if neighbor in self.units and self.units[neighbor].unit_type == self.units[node].enemy:
                possibilities_to_attack.append(neighbor)
        if not possibilities_to_attack:
            return None
        powers = [self.units[n].power for n in possibilities_to_attack]
        m = min(powers)
        return sorted([possibilities_to_attack[i] for i, p in enumerate(powers) if p == m])[0]

    def attack(self, node, target):
        self.units[target].power -= self.units[node].attack_power
        if self.units[target].power <= 0:
            del self.units[target]

    def fight(self):
        while not caves.combat_over:
            print(f'this is round {self.rounds}')
            ordered_units = self.get_ordered_units()
            for node, unit in ordered_units:
                if self.combat_over:
                    return
                if self.units.get(node) is not unit:
                    # this unit has been killed
                    continue
                target, distance = self.choose_target_to_approach(node)
                if target:
                    next_step = self.choose_step(node, target, distance)
                    self.move(node, next_step)
                    node = next_step
                target = self.choose_target_to_attack(node)
                if target:
                    self.attack(node, target)
            self.rounds += 1


if __name__ == '__main__':
    filename = 'input/Day15.txt'
    data = read_file(filename)

    caves = Caves(data, Part.PT1)
    caves.fight()
    print(f'The answer to Part 1 is {caves.rounds * caves.score}')

    caves = Caves(data, Part.PT2, 19)
    caves.fight()
    print(f'The number of elves are {len([u for n, u in caves.units.items() if u.unit_type=='E'])}')
    print(f'The answer to Part 1 is {caves.rounds * caves.score}')
