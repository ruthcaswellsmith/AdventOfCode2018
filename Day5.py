from utils import read_file

DIFF = 32

def react_polymer(p: str) -> str:
    stack = [p[-1]]
    p = p[:-1]
    while p:
        if not stack:
            stack = [p[-1]]
            p = p[:-1]
        last_char = stack.pop()
        if abs(ord(p[-1]) - ord(last_char)) != DIFF:
            stack.append(last_char)
            stack.append(p[-1])
        p = p[:-1]
    new_p = ""
    while stack:
        new_p += stack.pop()
    return new_p

if __name__ == '__main__':
    filename = 'input/Day5.txt'
    data = read_file(filename)

    new_polymer = react_polymer(data[0])

    print(f"The answer to part 1 is {len(new_polymer)}")

    lengths = {}
    for i in range(65, 91):
        polymer = data[0]
        polymer = polymer.replace(chr(i), "")
        polymer = polymer.replace(chr(i+DIFF), "")
        new_polymer = react_polymer(polymer)
        lengths[i] = len(new_polymer)
    print(f"The answer to part 2 is {min([v for v in lengths.values()])}")
