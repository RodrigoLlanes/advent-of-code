from pycp.all import run
from enum import Enum

from pycp.structures import grid


class Accessibility(Enum):
    OBSTACLE = 0
    POSSIBILITY = 1
    MANDATORY = 2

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


def get_neighbours(i, j, grid):
    left = accessibility({'-', 'L', 'F'}, grid[i][j-1])
    top = accessibility({'|', '7', 'F'}, grid[i-1][j])
    right = accessibility({'-', '7', 'J'}, grid[i][j+1])
    bottom = accessibility({'|', 'L', 'J'}, grid[i+1][j])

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


def main(lines: list[str]):
    lines.insert(0, '#' * (len(lines[0])+2))
    for i in range(len(lines)):
        lines[i] = '#' + lines[i] + '#'
    lines.append('#' * (len(lines[0])+2))
    lines = list(map(list, lines))

    prev = ''
    while prev != ''.join(''.join(line) for line in lines):
        prev = ''.join(''.join(line) for line in lines)
        for i in range(1, len(lines)-1):
            for j in range(1, len(lines[i])-1):
                if lines[i][j] == ".":
                    lines[i][j] = get_neighbours(i, j, lines)

    cost = 0
    for i in range(1, len(lines)-1):
        for j in range(1, len(lines[i])-1):
            if lines[i][j] not in ('.', '#'):
                cost += COSTS[lines[i][j]]* (1+ (i-1) + (j-1)*1000)
    print(cost)


if __name__ == '__main__':
    run(main)
