from pycp.all import run


def main(lines: list[str]):
    line = ''.join(lines)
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
            print(len(pattern))
            break


if __name__ == '__main__':
    run(main)
