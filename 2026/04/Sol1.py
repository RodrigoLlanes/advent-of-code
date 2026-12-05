from pycp.all import run


def main(lines: list[str]):
    instructions = 0
    for line in lines:
        for i in range(1, len(line)+1):
            pattern = list(line[0:i])
            for j, char in enumerate(line):
                idx = j % len(pattern)
                if char == '?':
                    continue
                elif pattern[idx] == '?':
                    pattern[idx] = char
                elif pattern[idx] != char:
                    break
            else:
                instructions += len(pattern)
                break
    print(instructions)


if __name__ == '__main__':
    run(main)
