from utils import read_file

if __name__ == '__main__':
    filename = 'input/Day1.txt'
    data = read_file(filename)

    frequency = 0
    for line in data:
        frequency += int(line)

    print(f"The answer to part 1 is {frequency}")

    frequency = 0
    frequencies = set()
    found = False
    while not found:
        for line in data:
            frequency += int(line)
            if frequency in frequencies:
                found = True
                break
            frequencies.add(frequency)
        if found:
            break

    print(f"The answer to part 2 is {frequency}")
