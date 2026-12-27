NUM_RECIPES = 513401

def move_elves(elves):
    new_elves = []
    for i in range(2):
        new_elves.append((elves[i] + recipes[elves[i]] + 1) % len(recipes))
    return new_elves

if __name__ == '__main__':

    recipes = [3, 7]
    elves = [0, 1]
    for i in range(NUM_RECIPES):
        result = str(recipes[elves[0]] + recipes[elves[1]])
        for c in result:
            recipes.append(int(c))
        elves = move_elves(elves)
    print(f'The answer to Part 1 is {"".join([str(c) for c in recipes[NUM_RECIPES:NUM_RECIPES+10]])}')

    recipes = [3, 7]
    elves = [0, 1]
    found = False
    target = [int(e) for e in str(NUM_RECIPES)]
    len_target = len(target)
    while not found:
        result = str(recipes[elves[0]] + recipes[elves[1]])
        for c in result:
            recipes.append(int(c))
        tail_ends = [recipes[-len_target:], recipes[-(len_target+1):-1]]
        for i, t in enumerate(tail_ends):
            if t == target:
                found = True
                break
        elves = move_elves(elves)
    print(f'The answer to Part 2 is {len(recipes)-len_target-i}')
