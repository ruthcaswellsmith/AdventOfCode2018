import numpy as np

def calculate_power(pos: tuple, serial: int) -> int:
    rack_id = pos[0] + 10
    power = rack_id * pos[1]
    power += serial
    power *= rack_id
    if len(str(power)) >= 3:
        power = int(str(power)[-3]) - 5
    else:
        power = -5
    return power


if __name__ == '__main__':

    results = []
    grid = np.zeros((300, 300))
    for x in range(1, 299):
        for y in range(1, 299):
            grid[(y, x)] = calculate_power((y, x), 1955)
    # Add shifted arrays to get the sum for each 3x3 square
    sums = sum(grid[dr:dr + grid.shape[0] - 2, dc:dc + grid.shape[1] - 2]
               for dr in range(3) for dc in range(3))
    r, c = np.unravel_index(sums.argmax(), sums.shape)
    print(f'The answer to Part 1 is {(int(r), int(c))}')

    max_power = -float('inf')
    for i in range(1, 300):
        sums = sum(grid[dr:dr + grid.shape[0] - (i-1), dc:dc + grid.shape[1] - (i-1)]
                   for dr in range(i) for dc in range(i))
        result = np.max(sums)
        if result > max_power:
            max_power = result
            best_i = i
            r, c = np.unravel_index(sums.argmax(), sums.shape)
    print(f'The answer to Part 2 is {(int(r), int(c), best_i)}')
