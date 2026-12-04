import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils import dict_from_file

input_path = 'challenges/Day 3: Foggy Forest/input'
forest = dict_from_file(input_path)

def count_squares(forest):
    trees = { (row, col) for row, rows in enumerate(forest) for col, cell in enumerate(rows) if cell == '#' }
    sorted_trees = sorted(trees)
    part1, part2 = 0, 0
    
    for i, (row, col) in enumerate(sorted_trees):
        for row2, col2 in sorted_trees[i + 1:]:
            dr, dc = row2 - row, col2 - col
            if dc <= 0: continue
            if (row + dc, col - dr) in trees and (row2 + dc, col2 - dr) in trees:
                part2 += 1
                if dr == 0: part1 += 1

    return part1, part2

print('Part 1, 2:', count_squares(forest))