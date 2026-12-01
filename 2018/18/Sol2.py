from pycp.all import *

from collections import defaultdict
from copy import copy


def parse(lines: list[str]):
    grid = defaultdict(lambda: None)
    for y, row in enumerate(lines):
        for x, cell in enumerate(row.strip()):
            grid[x, y] = cell
    return grid


def plot(grid):
    x_values, y_values = list(zip(*grid.keys()))
    min_x, max_x = min(x_values) - 1, max(x_values) + 1
    min_y, max_y = min(y_values) - 1, max(y_values) + 1

    for y in range(min_y, max_y + 1):
        row = ''
        for x in range(min_x, max_x + 1):
            if grid[x, y] is not None:
                row += grid[x, y]
        print(row)


def step(grid):
    next_grid = copy(grid)
    for (x, y), cell in copy(list(grid.items())):
        if cell is None:
            continue

        count = defaultdict(int)
        for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
            count[grid[x + dx, y + dy]] += 1

        if cell == '.':
            next_grid[x, y] = '|' if count['|'] >= 3 else '.'
        elif cell == '|':
            next_grid[x, y] = '#' if count['#'] >= 3 else '|'
        elif cell == '#':
            next_grid[x, y] = '#' if count['#'] >= 1 and count['|'] >= 1 else '.'
    return next_grid


def encode(grid, min_x, max_x, min_y, max_y):
    row = ''
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            if grid[x, y] is not None:
                row += grid[x, y]
    return row


def main(lines: list[str]):
    history = []
    history_set = set()
    grid = parse(lines)

    x_values, y_values = list(zip(*grid.keys()))
    min_x, max_x = min(x_values) - 1, max(x_values) + 1
    min_y, max_y = min(y_values) - 1, max(y_values) + 1

    row = encode(grid, min_x, max_x, min_y, max_y)
    history.append(row)
    history_set.add(row)

    iter = 0
    while True:
        grid = step(grid)
        iter += 1

        row = encode(grid, min_x, max_x, min_y, max_y)
        if row in history_set:
            i = history.index(row)
            loop_size = iter - i

            index = ((1000000000 - i) % loop_size) + i

            print(len([1 for cell in history[index] if cell == '#']) * len([1 for cell in history[index] if cell == '|']))
            break

        history.append(row)
        history_set.add(row)


if __name__ == '__main__':
    run(main)
