from copy import deepcopy
from functools import reduce

from pycp.all import run, Point, Grid, DIRECTIONS4
from enum import Enum

from pycp.cache import cache


class Accessibility(Enum):
    OBSTACLE = 0
    POSSIBILITY = 1
    MANDATORY = 2

LEFT = Point(-1, 0)
RIGHT = Point(1, 0)
TOP = Point(0, -1)
BOTTOM = Point(0, 1)

WAYS = {
    '|': {Point(0, -1), Point(0, 1)},
    '-': {Point(1, 0), Point(-1, 0)},
    'F': {Point(0, 1), Point(1, 0)},
    '7': {Point(0, 1), Point(-1, 0)},
    'L': {Point(0, -1), Point(1, 0)},
    'J': {Point(0, -1), Point(-1, 0)},
    '#': set(),
    '.': {Point(0, -1), Point(0, 1), Point(1, 0), Point(-1, 0)},
}

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


def accessibility(mandatory, symbol):
    if symbol == '#':
        return Accessibility.OBSTACLE
    elif symbol == '.':
        return Accessibility.POSSIBILITY
    elif symbol in mandatory:
        return Accessibility.MANDATORY
    else:
        return Accessibility.OBSTACLE


def get_options(pos, grid):
    left = Point(1, 0) in WAYS[grid[pos + LEFT]]
    top = Point(0, 1) in WAYS[grid[pos + TOP]]
    right = Point(-1, 0) in WAYS[grid[pos + RIGHT]]
    bottom = Point(0, -1) in WAYS[grid[pos + BOTTOM]]

    left_access = accessibility({'-', 'L', 'F'}, grid[pos + LEFT])
    top_access = accessibility({'|', '7', 'F'}, grid[pos + TOP])
    right_access = accessibility({'-', '7', 'J'}, grid[pos + RIGHT])
    bottom_access = accessibility({'|', 'L', 'J'}, grid[pos + BOTTOM])

    n_mandatory = sum(1 for acces in [left_access, top_access, right_access, bottom_access]
                      if acces == Accessibility.MANDATORY)
    options = []
    if left and top:
        options.append('J')
    if left and right:
        options.append('-')
    if left and bottom:
        options.append('7')
    if top and right:
        options.append('L')
    if top and bottom:
        options.append('|')
    if right and bottom:
        options.append('F')

    if n_mandatory == 0:
        return options
    elif n_mandatory == 1:
        mandatory_dir = None
        if left_access == Accessibility.MANDATORY:
            mandatory_dir = Point(-1, 0)
        elif top_access == Accessibility.MANDATORY:
            mandatory_dir = Point(0, -1)
        elif right_access == Accessibility.MANDATORY:
            mandatory_dir = Point(1, 0)
        elif bottom_access == Accessibility.MANDATORY:
            mandatory_dir = Point(0, 1)
        return list(filter(lambda x: mandatory_dir in WAYS[x],options))
    elif n_mandatory == 2:
        match (left_access, top_access, right_access, bottom_access):
            case (Accessibility.MANDATORY, Accessibility.MANDATORY, right, bottom):
                return ['J']
            case (Accessibility.MANDATORY, top, Accessibility.MANDATORY, bottom):
                return ['-']
            case (Accessibility.MANDATORY, top, right, Accessibility.MANDATORY):
                return ['7']
            case (left, Accessibility.MANDATORY, Accessibility.MANDATORY, bottom):
                return ['L']
            case (left, Accessibility.MANDATORY, right, Accessibility.MANDATORY):
                return ['|']
            case (left, top, Accessibility.MANDATORY, Accessibility.MANDATORY):
                return ['F']
    else:
        return []


def get_neighbours(pos, grid):
    options = get_options(pos, grid)
    if len(options) == 1:
        return options[0]
    else:
        return '.'


def is_loop(pos, grid):
    visited = set()
    dir = -list(WAYS[grid[pos]])[0]
    while grid[pos] != '.' and pos not in visited:
        visited.add(pos)
        dirs = WAYS[grid[pos]].copy()
        dirs.remove(-dir)
        dir = list(dirs)[0]
        pos += dir

    return pos in visited


def has_loops(area, grid):
    for pos in area:
        if grid[pos] != '.' and is_loop(pos, grid):
            return True
    return False


def is_correct(grid):
    visited = set()
    pos = Point(1, 1)
    dir = -list(WAYS[grid[pos]])[0]
    while pos not in visited:
        visited.add(pos)
        dirs = WAYS[grid[pos]].copy()
        dirs.remove(-dir)
        dir = list(dirs)[0]
        pos += dir
    return len(visited) == sum(1 for _, value in grid.items() if value != '#')


def solve_area(grid, area):
    grid = deepcopy(grid)
    prev = ''
    while prev != grid_to_string(grid):
        prev = grid_to_string(grid)
        for pos in area:
            if grid[pos] == ".":
                grid[pos] = get_neighbours(pos, grid)

    fulfilled = all(value != '.' for pos, value in grid.items())
    if has_loops(area, grid) and not (fulfilled and is_correct(grid)):
        return []

    if all(grid[pos] != '.' for pos in area):
        return [{pos: grid[pos] for pos in area}]
    else:
        missing_area = {pos for pos in area if grid[pos] == '.'}
        pos = list(missing_area)[0]
        solutions = []
        for option in get_options(pos, grid):
            grid[pos] = option
            solutions.extend(solve_area(grid, area))
        return solutions


def grid_to_string(grid):
    string = ''
    for _, value in grid.items():
        string += value
    return string


def find_area(grid, pos):
    area = set()
    to_check = [pos]
    while len(to_check) > 0:
        p = to_check.pop()
        area.add(p)
        for dir in DIRECTIONS4:
            new_pos = p + dir
            if grid[new_pos] == '.' and new_pos not in area:
                to_check.append(new_pos)
    return area


def solve(grid, possibilities):
    if len(possibilities) == 0:
        if is_correct(grid):
            return grid
        else:
            return None

    for possibility in possibilities[0]:
        for pos, value in possibility.items():
            grid[pos] = value
        sol = solve(grid, possibilities[1:])
        if sol is not None:
            return sol
    return None


def main(lines: list[str]):
    lines.insert(0, '#' * (len(lines[0])+2))
    for i in range(len(lines)):
        lines[i] = '#' + lines[i] + '#'
    lines.append('#' * (len(lines[0])+2))
    lines = list(map(list, lines))
    grid = Grid(lines, rev=True)

    prev = ''
    while prev != grid_to_string(grid):
        prev = grid_to_string(grid)
        for pos, value in grid.items():
            if value == ".":
                grid[pos] = get_neighbours(pos, grid)

    gaps = []
    checked = set()
    for pos, value in grid.items():
        if value == '.' and pos not in checked:
            gaps.append(find_area(grid, pos))
            checked.update(gaps[-1])

    possibilities = []
    for area in gaps:
        solutions = solve_area(grid, area)
        if len(solutions) == 1:
            for pos, value in solutions[0].items():
                grid[pos] = value
        else:
            possibilities.append(solutions)

    grid = solve(grid, possibilities)
    cost = 0
    for pos, value in grid.items():
        if value not in ('.', '#'):
            cost += COSTS[value]* (1+ (pos.y-1) + (pos.x-1)*1000)
    print(cost)


if __name__ == '__main__':
    run(main)
