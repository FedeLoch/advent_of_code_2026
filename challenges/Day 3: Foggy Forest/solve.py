input_path = 'challenges/Day 3: Foggy Forest/input0'
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils import dict_from_file

forest = dict_from_file(input_path)
corners = [ (0, 0), (len(forest)-1, len(forest[0])-1), (0, len(forest[0])-1), (len(forest)-1, 0) ]
all_diagonals = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

is_tree = lambda point, forest: (
    point[0] >= 0 and point[1] >= 0 and point[0] < len(forest) and
    point[1] < len(forest[0]) and forest[point[0]][point[1]] == '#'
)

def diagonals(forest, corner):
    for diag in all_diagonals:
        yield (corner[0]+diag[0], corner[1]+diag[1])

def is_square(diag, corner, forest):
    return is_tree(diag, forest) and is_tree((corner[0], diag[1]), forest) and is_tree((diag[0], corner[1]), forest)

squares = set()
for corner in corners:
    if is_tree(corner, forest):
        for diag in diagonals(forest, corner):
            if is_square(diag, corner, forest): squares.add(diag)

print('Part 1: ', len(squares))