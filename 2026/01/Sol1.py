from collections import Counter

from pycp.all import run


def parse(line: str):
    return int(line)


def main(lines: list[int]):
    a, b, c = list(sorted(Counter(lines).items(), key=lambda x: x[1], reverse=True))[0:3]
    print(a[0]*b[0]*c[0])


if __name__ == '__main__':
    run(main, parse)
