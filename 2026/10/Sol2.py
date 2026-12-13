from pycp.all import run, Grid, Heap, DIRECTIONS4


def parse(lines: list[str]):
    grids = [[]]
    for line in lines:
        if len(line.strip()) == 0:
            grids.append([])
        else:
            grids[-1].append(list(line))
    return [Grid(grid, rev=True) for grid in grids]


def shortest_path_length(grid, pos):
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


def find_path(grid, positions, distances):
    heap = Heap([[sum(distances[p] for p in positions), 0, positions]])
    shortest_paths = {}
    best = float('inf')
    while len(heap):
        _, path_length, positions = heap.pop()

        if path_length + max(distances[p] for p in positions) >= best:
            continue
        if tuple(positions) in shortest_paths and shortest_paths[tuple(positions)] <= path_length:
            continue
        shortest_paths[tuple(positions)] = path_length

        if all(grid[pos] == 'S' for pos in positions):
            best = path_length
        else:
            for dir in DIRECTIONS4:
                new_positions = [pos + dir if grid[pos+dir] != '#' else pos for pos in positions]
                heap.push([sum(distances[p] for p in new_positions), path_length+1, new_positions])
    return best


def main(lines: list[str]):
    grids = parse(lines)
    res = 1
    for grid in grids:
        distances = {pos: shortest_path_length(grid, pos) for pos, value in grid.items() if value != '#'}
        positions = [pos for pos, value in grid.items() if value == '@']
        res *= find_path(grid, positions, distances)
    print(res)


if __name__ == '__main__':
    run(main)
