input_path = 'challenges/Day 3: Foggy Forest/input'
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils import dict_from_file, is_valid

forest = dict_from_file(input_path)
corners = [ (0, 0), (len(forest)-1, len(forest[0])-1), (0, len(forest[0])-1), (len(forest)-1, 0) ]
diagonal_direction = {
    (0, 0): (1, 1),
    (len(forest)-1, 0): (-1, 1),
    (0, len(forest[0])-1): (+1, -1),
    (len(forest)-1, len(forest[0])-1): (-1, -1)
}

is_tree = lambda point, forest: (is_valid(point, forest) and forest[point[0]][point[1]] == '#')

def diagonals(corner, forest):
    all_points, dir = [], diagonal_direction[corner]
    current = [corner[0]+dir[0], corner[1]+dir[1]]
    while is_valid(current, forest):
        all_points.append(current)
        current = [current[0]+dir[0], current[1]+dir[1]]
    return all_points

squares = set()
for corner in corners:
    if is_tree(corner, forest):
        for diag in diagonals(corner, forest):
            if is_tree((corner[0], diag[1]), forest) and is_tree((diag[0], corner[1]), forest):
                squares.add(tuple(sorted(
                    [tuple(corner), tuple(diag), tuple([corner[0], diag[1]]), tuple([diag[0], corner[1]])]
                )))

print('Part 1: ', len(squares))