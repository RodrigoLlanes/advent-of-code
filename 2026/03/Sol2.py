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
            max_d = max(max_dx, max_dy)*2
            for d in range(1, max_d+1):
                for di in range(1, d+1):
                    dj = d - di
                    if i+di < height and j+dj < width and i-dj >= 0 and j+di < width and 0 <= i+di-dj < height and j+dj+di < width:
                        if lines[i+di][j+dj] == lines[i-dj][j+di] == lines[i+di-dj][j+dj+di] == '#':
                            squares += 1

    print(squares)


if __name__ == '__main__':
    run(main)
