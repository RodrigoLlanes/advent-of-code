from pycp.all import run


def main(lines: list[str]):
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    i = 1
    while len(seed) <= start + length:
        segment = seed[i - 1:i - 1 + i]
        seed += ''.join(reversed(segment))
        i += 1
    print(seed[start - 1:start - 1 + length])


if __name__ == '__main__':
    run(main)
