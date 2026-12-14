from pycp.all import run


def main(lines: list[str]):
    values = {2026}
    lines = list(reversed(lines))
    for i, line in enumerate(lines):
        print(len(values), i, len(lines))
        new_values = set()
        _, _, a, op, b, *remaining = line.split()
        comp, condition = None, None
        if len(remaining) > 0:
            _, _, comp, condition = remaining
            condition = int(condition)

        for value in values:
            new_value = value
            if a == 'acc':
                if op == '+':
                    new_value -= int(b)
                else:
                    new_value += int(b)
            elif b == 'acc':
                if op == '+': # acc = a + prev -> prev = acc - a
                    new_value -= int(a)
                else: # acc = a - prev -> prev = a - acc
                    new_value = int(a) - value

            if comp is not None and condition is not None:
                if (comp == '>' and value <= condition) or (comp == '<' and value >= condition):
                    new_values.add(value)
                if (comp == '>' and new_value > condition) or (comp == '<' and new_value < condition):
                    new_values.add(new_value)
            else:
                new_values.add(new_value)
        values = new_values

    print(values)
    print(len(values))

if __name__ == '__main__':
    run(main)
