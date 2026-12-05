from pycp.all import run


def main(lines: list[str]):
    squares = 0
    width = len(lines[0])
    height = len(lines)
    for i, line in enumerate(lines):
        for j, cell in enumerate(line):
            if cell == '.':
                continue
            max_dx = width - j - 1
            max_dy = height - i - 1
            max_d = min(max_dx, max_dy)
            for d in range(1, max_d+1):
                if lines[i+d][j] == lines[i][j+d] == lines[i+d][j+d] == '#':
                    squares += 1
    print(squares)


if __name__ == '__main__':
    run(main)
