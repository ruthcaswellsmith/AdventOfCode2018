from utils import read_file

class Node:
    def __init__(self, line: str, ind: int):
        self.start = ind
        self.num_children, lc = self.get_next_num(line, ind)
        self.num_metadata, lm = self.get_next_num(line, ind + lc + 1)
        self.len_header = lc + lm + 2
        self.metadata = []
        self.children = []

    @property
    def sum_of_metadata(self):
        return sum(self.metadata)

    @staticmethod
    def get_next_num(line: str, ind: int) -> tuple[int, int]:
        try:
            sp = line[ind:].index(' ')
        except ValueError:
            return int(line[ind:]), 0
        return int(line[ind:][:sp]), sp

    def find_value(self) -> int:
        if not self.children:
            return self.sum_of_metadata
        else:
            v = 0
            for m in self.metadata:
                if m > len(self.children):
                    v += 0
                else:
                    v += self.children[m - 1].find_value()
            return v

def build_tree(line: str) -> Node:
    ind = 0
    tree = Node(line, ind)
    ind += tree.len_header
    stack = [(tree, tree.num_children)]
    while ind < len(line):
        # Look at last value on stack
        node, children = stack[-1]
        if children == 0:
            for i in range(node.num_metadata):
                m, l = node.get_next_num(line, ind)
                node.metadata.append(m)
                ind += l + 1
            # we're done with this node pop the stack
            stack.pop()
        else:
            child = Node(line, ind)
            node.children.append(child)
            ind += child.len_header
            node, children = stack[-1]
            stack[-1] = (node, children-1)
            stack.append((child, child.num_children))

    return tree


if __name__ == '__main__':
    filename = 'input/Day8.txt'
    data = read_file(filename)

    tree = build_tree(data[0])

    stack = [tree]
    total_metadata = 0
    while stack:
        node = stack.pop()
        total_metadata += node.sum_of_metadata
        for child in node.children:
            stack.append(child)
    print(f'The answer to Part 1 is {total_metadata}')

    print(f'The answer to Part 2 is {tree.find_value()}')
