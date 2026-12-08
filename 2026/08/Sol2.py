from pycp.all import run


def main(lines: list[str]):
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) + 100000000000000
    length = int(lines[2].split()[-1])
    seed_size = len(seed)

    indices = {}
    i = 1
    last_value = seed_size
    while last_value < start+length:
        indices[last_value+1, last_value+i] = i
        last_value = last_value + i
        i += 1

    result = ''
    for i in range(start, start+length):
        index = i
        while not (1 <= index <= seed_size):
            for (a, b), d in indices.items():
                if a <= index <= b:
                    index = d + d - (index - a + 1)
                    break
        result += seed[index-1]
    print(result)


if __name__ == '__main__':
    run(main)
