from copy import deepcopy

from pycp.all import run, Point, Grid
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

def accessibility(mandatories, symbol):
    if symbol == '#':
        return Accessibility.OBSTACLE
    elif symbol == '.':
        return Accessibility.POSSIBILITY
    elif symbol in mandatories:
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
    left = accessibility({'-', 'L', 'F'}, grid[pos + LEFT])
    top = accessibility({'|', '7', 'F'}, grid[pos + TOP])
    right = accessibility({'-', '7', 'J'}, grid[pos + RIGHT])
    bottom = accessibility({'|', 'L', 'J'}, grid[pos + BOTTOM])

    match (left, top, right, bottom):
        case (Accessibility.MANDATORY, Accessibility.MANDATORY, right, bottom):
            return 'J'
        case (left, top, Accessibility.OBSTACLE, Accessibility.OBSTACLE):
            return 'J'
        case (Accessibility.MANDATORY, top, Accessibility.MANDATORY, bottom):
            return '-'
        case (left, Accessibility.OBSTACLE, right, Accessibility.OBSTACLE):
            return '-'
        case (Accessibility.MANDATORY, top, right, Accessibility.MANDATORY):
            return '7'
        case (left, Accessibility.OBSTACLE, Accessibility.OBSTACLE, bottom):
            return '7'
        case (left, Accessibility.MANDATORY, Accessibility.MANDATORY, bottom):
            return 'L'
        case (Accessibility.OBSTACLE, top, right, Accessibility.OBSTACLE):
            return 'L'
        case (left, Accessibility.MANDATORY, right, Accessibility.MANDATORY):
            return '|'
        case (Accessibility.OBSTACLE, top, Accessibility.OBSTACLE, bottom):
            return '|'
        case (left, top, Accessibility.MANDATORY, Accessibility.MANDATORY):
            return 'F'
        case (Accessibility.OBSTACLE, Accessibility.OBSTACLE, right, bottom):
            return 'F'
    return '.'

#@cache()
def solve(grid, dir, pos, visited):
    while grid[pos] != '.' and pos not in visited:
        visited.add(pos)
        dirs = WAYS[grid[pos]].copy()
        dirs.remove(-dir)
        dir = list(dirs)[0]
        pos += dir

    if pos in visited:
        if all(value != '.' for _, value in grid.items()):
            return grid
        return None

    options = get_options(pos, grid)
    for option in options:
        grid[pos] = option
        dirs = WAYS[option].copy()
        dirs.remove(-dir)
        new_dir = list(dirs)[0]
        sol = solve(grid, new_dir, pos + new_dir, visited.copy())
        if sol is not None:
            return sol
        else:
            grid[pos] = '.'
    return None


def grid_to_string(grid):
    string = ''
    for _, value in grid.items():
        string += value
    return string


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


    for row in grid.grid:
        print(''.join(row))

    sol = solve(grid, Point(0, -1), Point(1, 1), set())
    cost = 0
    for pos, value in sol.items():
        if value not in ('.', '#'):
            cost += COSTS[value] * (1 + (pos.y - 1) + (pos.x - 1) * 1000)
    print(cost)

    for row in sol.grid:
        print(''.join(row))
    #TODO: Segmentar los huecos y resolver cada uno por separado


if __name__ == '__main__':
    run(main)
