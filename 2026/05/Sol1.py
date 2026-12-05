from pycp.all import run

def apply(op, value):
    op = op[1:-1]
    if op == 'oct':
        return int(oct(value)[2:])
    elif op == 'bksp':
        return int(str(value)[:-1]) if value > 9 else 0
    elif '->' in op:
        a, b = op.split('->')
        return int(str(value).replace(a, b))
    elif op.startswith('/'):
        return value // int(op[1:])
    elif op.startswith('*'):
        return value * int(op[1:])
    else:
        return int(str(value)+op)


def calculate(buttons, value, iters=3):
    results = set()
    for button in buttons:
        res = apply(button, value)
        results.add(res)
        if iters > 1:
            results = results.union(calculate(buttons, res, iters-1))
    return results


def main(lines: list[str]):
    buttons = lines[0].split()
    print(sum(calculate(buttons, 0)))


if __name__ == '__main__':
    run(main)
