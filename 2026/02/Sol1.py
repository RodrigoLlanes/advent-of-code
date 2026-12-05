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

    total_distance = 0
    current_color = pattern[0]
    for next_color in program:
        total_distance += distances[current_color, next_color]
        current_color = next_color
    print(total_distance)


if __name__ == '__main__':
    run(main)
