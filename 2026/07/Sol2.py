from pycp.all import run, Point, defaultdict, cache

from sympy import symbols, Eq, solve


def main(lines: list[str]):
    relative_positions = defaultdict(list)
    between_positions = defaultdict(list)
    at_the_corner = defaultdict(list)
    locations = {}

    for line in lines:
        if ' is at ' in line:
            tag, position = line.split(' is at ')
            position = Point(*map(int, position.split(',')))
            locations[tag] = position
        elif ' is between ' in line:
            tag, position = line.split(' is between ')
            a, b = position.split(' and ')
            between_positions[tag].append((a, b))
            at_the_corner[a].append((b, tag))
            at_the_corner[b].append((a, tag))
        else:
            tag, position = line.split(' is ')
            position, relative_to = position.split(' from ')
            position = Point(*map(int, position.split(',')))
            relative_positions[tag].append((position, relative_to))
            relative_positions[relative_to].append((-position, tag))

    relevant_symbols = set()

    def find_relevant(tag):
        if tag in relevant_symbols:
            return
        relevant_symbols.add(tag)

        for a, b in between_positions[tag]:
            find_relevant(a)
            find_relevant(b)

        for a, b in at_the_corner[tag]:
            find_relevant(a)
            find_relevant(b)

        for _, a in relative_positions[tag]:
            find_relevant(a)

    find_relevant('X')

    @cache(0)
    def get_symbols(tag):
        return symbols(f'{tag}_x {tag}_y')

    equations = []
    for tag in relevant_symbols:
        if tag in locations:
            position = locations[tag]
            tag_x, tag_y = get_symbols(tag)
            equations.append(Eq(tag_x, position.x))
            equations.append(Eq(tag_y, position.y))

        for (a, b) in between_positions[tag]:
            tag_x, tag_y = get_symbols(tag)
            a_x, a_y = get_symbols(a)
            b_x, b_y = get_symbols(b)
            equations.append(Eq((a_x + b_x)/2, tag_x))
            equations.append(Eq((a_y + b_y)/2, tag_y))

        for position, relative_to in relative_positions[tag]:
            tag_x, tag_y = get_symbols(tag)
            other_x, other_y = get_symbols(relative_to)
            equations.append(Eq(other_x + position.x, tag_x))
            equations.append(Eq(other_y + position.y, tag_y))

    relevant_symbols = [symbol for tag in relevant_symbols for symbol in get_symbols(tag)]
    solution = solve(equations, relevant_symbols, dict=True)

    if solution:
        x, y = get_symbols('X')
        x, y = solution[0][x], solution[0][y]
        print(f'{x},{y}')


if __name__ == '__main__':
    run(main)
