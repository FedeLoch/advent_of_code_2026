from functools import reduce
input_path = 'challenges/Day 2: Fulminating Farmland/input'

distances = {
    'r': {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5},
    'o': {'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4},
    'y': {'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3},
    'g': {'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2},
    'b': {'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1},
    'v': {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
}

distance = lambda program: reduce(lambda state, current:
    (current, distances[state[0]][current] + state[1]), program, ('r', 0))[1]

def long_distance(program):
    dist, current = 0, 'r'
    while (program):
      program.sort(key = lambda c: distances[current][c])
      target = program.pop()
      dist += distances[current][target]
      current = target
    return dist

with open(input_path) as f:
  for line in f:
    print('Part 1:', distance(line[:-1]))
    print('Part 2:', long_distance(list(line[:-1])))