from collections import Counter

from pycp.all import run


def main(lines: list[str]):
    program = lines[0]
    pattern = 'roygbv'
    distances = {}
    for src in pattern:
        for dst in pattern:
            start_idx = (pattern + pattern).find(src)
            distance = (pattern + pattern).find(dst, start_idx + 1) - start_idx
            distances[src, dst] = distance

    n_colors = Counter(program)
    colors = set(pattern)
    last_color = 'r'
    new_program = ''
    while len(colors):
        next_color = sorted(list(colors), reverse=True, key=lambda x: distances[last_color, x])[0]
        last_color = next_color
        colors.remove(next_color)
        new_program += next_color * n_colors[next_color]

    total_distance = 0
    current_color = pattern[0]
    for next_color in new_program:
        total_distance += distances[current_color, next_color]
        current_color = next_color
    print(total_distance)


if __name__ == '__main__':
    run(main)
