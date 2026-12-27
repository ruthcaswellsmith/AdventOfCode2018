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
