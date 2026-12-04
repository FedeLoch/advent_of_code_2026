input_path = 'challenges/Day 3: Foggy Forest/input'
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils import dict_from_file, is_valid

forest = dict_from_file(input_path)
diagonal_direction = [ (1, 1), (-1, 1), (1, -1), (-1, -1) ]

is_tree = lambda point, forest: (is_valid(point, forest) and forest[point[0]][point[1]] == '#')

def all_diagonals(point, forest):
    all_points = []
    for dir in diagonal_direction:
        all_points.extend(diagonals(point, forest, dir))
    return all_points

def diagonals(point, forest, dir):
    all_points = []
    current = [point[0]+dir[0], point[1]+dir[1]]
    while is_valid(current, forest):
        if is_tree(current, forest): all_points.append(current)

        current = [current[0]+dir[0], current[1]+dir[1]]
    return all_points

squares = set()
for row in range(len(forest)):
    for col in range(len(forest[row])):
        point = [row, col]
        if is_tree(point, forest):
            for diag in all_diagonals(point, forest):
                if is_tree((point[0], diag[1]), forest) and is_tree((diag[0], point[1]), forest):
                    print(point, diag, tuple([point[0], diag[1]]), tuple([diag[0], point[1]]))
                    squares.add(tuple(sorted(
                        [tuple(point), tuple(diag), tuple([point[0], diag[1]]), tuple([diag[0], point[1]])]
                    )))

print('Part 1: ', len(squares))