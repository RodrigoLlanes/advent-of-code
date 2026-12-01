import re
from collections import defaultdict
from enum import Enum
from os import getenv

from dotenv import load_dotenv
from pycp.all import *
from requests import get


class Tile(Enum):
    SAND = 0
    CLAY = 1
    FLOWING = 2
    STABLE = 3
    REST = 4


def plot(data):
    x_values, y_values = list(zip(*data))
    min_x, max_x = min(x_values) - 1, max(x_values) + 1
    min_y, max_y = min(y_values) - 1, max(y_values) + 1
    with open('out', 'w') as f:
        for y in range(min_y, max_y + 1):
            res = ''
            for x in range(min_x, max_x + 1):
                res += {
                    Tile.SAND: ' ',
                    Tile.CLAY: '#',
                    Tile.FLOWING: '|',
                    Tile.STABLE: '~',
                    Tile.REST: 'O'
                }[data[x, y]]
            f.write(res + '\n')


def parse(lines: list[str]):
    data = defaultdict(lambda: Tile.SAND)
    min_y, max_y = float('inf'), float('-inf')
    for line in lines:
        match = re.match(r'x=(\d+), y=(\d+)..(\d+)', line)
        if match:
            x, y0, y1 = map(int, [match[1], match[2], match[3]])
            for y in range(y0, y1 + 1):
                data[x, y] = Tile.CLAY
                min_y = min(min_y, y)
                max_y = max(max_y, y)
        else:
            match = re.match(r'y=(\d+), x=(\d+)..(\d+)', line)
            y, x0, x1 = map(int, [match[1], match[2], match[3]])
            for x in range(x0, x1 + 1):
                data[x, y] = Tile.CLAY
            min_y = min(min_y, y)
            max_y = max(max_y, y)
    return data, min_y, max_y


def step(data, max_y):
    heap = Heap([(500, 0)])
    history = set()
    candidates = []
    while len(heap):
        x, y = heap.pop()
        if (x, y) in history:
            continue
        history.add((x, y))

        if data[x, y + 1] in {Tile.SAND, Tile.FLOWING, Tile.STABLE}:
            data[x, y] = Tile.FLOWING
            if y + 1 > max_y:
                continue
            heap.push((x, y + 1))
            y += 1
            continue
        elif data[x, y + 1] in {Tile.CLAY, Tile.REST}:
            data[x, y] = Tile.STABLE
            candidates.append((x, y))
            if data[x + 1, y] in {Tile.SAND, Tile.FLOWING, Tile.STABLE}:
                heap.push((x + 1, y))
            if data[x - 1, y] in {Tile.SAND, Tile.FLOWING, Tile.STABLE}:
                heap.push((x - 1, y))

    changed = False
    for x, y in candidates:
        stable = True
        for dx, nx in [(-1, x), (1, x + 1)]:
            while True:
                if data[nx, y] == Tile.STABLE:
                    nx += dx
                    continue
                if data[nx, y] == Tile.CLAY:
                    break
                stable = False
                break
        if not stable:
            continue
        changed = True
        for dx, nx in [(-1, x), (1, x + 1)]:
            while True:
                if data[nx, y] == Tile.STABLE:
                    data[nx, y] = Tile.REST
                    nx += dx
                else:
                    break

    return changed


def main(data: list[str]):
    data, min_y, max_y = parse(data)
    while step(data, max_y):
        pass
    print(len([1 for (x, y), v in data.items() if v == Tile.REST and max_y >= y >= min_y]))


if __name__ == '__main__':
    run(main)
