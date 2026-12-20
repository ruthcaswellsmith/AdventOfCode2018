from utils import read_file

if __name__ == '__main__':
    filename = 'input/Day2.txt'
    data = read_file(filename)

    count_of_duplicates, count_of_triplicates = 0, 0
    for line in data:
        unique = {c for c in line}
        duplicates, triplicates = False, False
        for c in unique:
            duplicates = True if duplicates else line.count(c) == 2
            triplicates = True if triplicates else line.count(c) == 3
            if duplicates and triplicates:
                break
        if duplicates:
            count_of_duplicates += 1
        if triplicates:
            count_of_triplicates += 1

    print(f"The answer to part 1 is {count_of_duplicates * count_of_triplicates}")

    target_len = len(data[0]) - 1
    common = None
    for i in range(len(data) - 1):
        for j in range(i + 1, len(data)):
            matches = [c1 == c2 for c1, c2 in zip(data[i], data[j])]
            if sum(matches) == target_len:
                common = [c for c, m in zip(data[i], matches) if m]
                break
        if common:
            break

    print(f"The answer to part 2 is {''.join(common)}")
