from pycp.all import run, defaultdict, Heap, Point

INF = float('inf')
TARGETS = {
    '1': Point(47, 30),
    '2': Point(29, 59),
    '3': Point(56, 35)
}


def find_shortest_path(start, end, connections):
    heap = Heap([(0, (start,))])
    visited = defaultdict(lambda: INF)
    final_path = None
    while len(heap):
        length, path = heap.pop()
        last = path[-1]
        if length >= visited[last]:
            continue
        visited[last] = length

        if last == end:
            final_path = path
        else:
            for connection in connections[last]:
                heap.push((length + 1, tuple(list(path) + [connection])))
    return final_path


def main(lines: list[str]):
    connections = defaultdict(set)
    for line in lines:
        a, b = map(lambda x: x.split(','), line.split('-'))
        for element in a:
            for other in b:
                connections[element].add(other)
                connections[other].add(element)

    vertices = [k for k, v in connections.items() if len(v) == 2]
    n_borders = len([k for k, v in connections.items() if len(v) == 3])
    border_size = n_borders//4 + 2
    borders = {}
    opposite_vertices = []
    for i, a in enumerate(vertices):
        for b in vertices[i+1:]:
            path = find_shortest_path(a, b, connections)
            borders[a, b] = borders[b, a] = path
            if len(path) == border_size * 2 - 1:
                opposite_vertices.append([a, b])

    origin = opposite_vertices[0][0]
    positions = {}
    for node in ['1', '2', '3', '2026']:
        x = min(len(find_shortest_path(node, border, connections)) for border in borders[origin, opposite_vertices[1][0]])
        y = min(len(find_shortest_path(node, border, connections)) for border in borders[origin, opposite_vertices[1][1]])
        positions[node] = Point(x, y)

    for _ in range(2):
        for _ in range(4):
            d_pos = TARGETS['1'] - positions['1']
            if all(positions[k] + d_pos == TARGETS[k] for k in ['1', '2', '3']):
                x, y = positions['2026'] + d_pos
                print(f'{x},{y}')
                break

            # Rotate
            for k, v in positions.items():
                positions[k] = Point(border_size - v.y - 1, v.x)
        # Flip
        for k, v in positions.items():
            positions[k] = Point(border_size - v.x - 1, v.y)


if __name__ == '__main__':
    run(main)
