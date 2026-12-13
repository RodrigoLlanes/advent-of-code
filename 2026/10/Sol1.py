from pycp.all import run, Grid, Heap, DIRECTIONS4


def parse(lines: list[str]):
    grids = [[]]
    for line in lines:
        if len(line.strip()) == 0:
            grids.append([])
        else:
            grids[-1].append(list(line))
    return [Grid(grid, rev=True) for grid in grids]


def find_path(grid, pos):
    heap = Heap([[0, pos]])
    shortest_paths = {}
    while len(heap):
        path_length, pos = heap.pop()

        if pos in shortest_paths:
            continue
        shortest_paths[pos] = path_length

        if grid[pos] == 'S':
            return path_length
        else:
            for dir in DIRECTIONS4:
                if grid[pos+dir] != '#':
                    heap.push([path_length+1, pos+dir])
    assert False


def main(lines: list[str]):
    grids = parse(lines)
    res = 1
    for grid in grids:
        n_instructions = 0
        for pos, value in grid.items():
            if value == '@':
               n_instructions += find_path(grid, pos)
        res *= n_instructions
    print(res)


if __name__ == '__main__':
    run(main)
