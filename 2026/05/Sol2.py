from pycp.all import run, Heap


def apply(op, value):
    op = op[1:-1]
    if op == 'oct':
        res = int(oct(value)[2:])
    elif op == 'bksp':
        res = int(str(value)[:-1]) if value > 9 else 0
    elif '->' in op:
        a, b = op.split('->')
        res = int(str(value).replace(a, b))
    elif op.startswith('/'):
        res = value // int(op[1:])
    elif op.startswith('*'):
        res = value * int(op[1:])
    else:
        res = int(str(value)+op)

    if len(str(res)) > 4:
        return value
    else:
        return res


def main(lines: list[str]):
    buttons = lines[0].split()
    visited = {0}
    heap = Heap([0])
    while len(heap):
        value = heap.pop()
        for button in buttons:
            res = apply(button, value)
            if res in visited:
                continue
            visited.add(res)
            heap.push(res)
    print(sum(visited))


if __name__ == '__main__':
    run(main)
