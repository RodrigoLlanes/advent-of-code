from pycp.all import run


def main(lines: list[str]):
    acc = 2026
    for line in lines:
        _, _, a, op, b, *remaining = line.split()
        if len(remaining) > 0:
            _, _, comp, value = remaining
            if (comp == '>' and acc <= int(value)) or (comp == '<' and acc >= int(value)):
                continue

        a = acc if a == 'acc' else int(a)
        b = acc if b == 'acc' else int(b)
        if op == '+':
            acc = a + b
        else:
            acc = a - b
    print(acc)

if __name__ == '__main__':
    run(main)
