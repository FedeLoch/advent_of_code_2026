input_path = 'challenges/Day 1: Dusty Shed/input'

bag = {}

with open(input_path) as f:
  for line in f:
    id = int(line[:-1])
    if id not in bag: bag[id] = 1
    else: bag[id] += 1 

bag = list(sorted(bag.items(), key=lambda item: item[1]))

# Part 1
print('Part 1:', bag[-1][0] * bag[-2][0] * bag[-3][0])

# Part 2
print('Part 2:', bag[0][0] * bag[1][0] * bag[2][0])