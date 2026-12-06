from pycp.all import run, defaultdict, Heap

INF = float('inf')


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

    opposite_vertices_1, opposite_vertices_2 = opposite_vertices
    border_center_1 = borders[opposite_vertices_1[0], opposite_vertices_2[0]][border_size//2]
    border_center_2 = borders[opposite_vertices_1[1], opposite_vertices_2[1]][border_size//2]
    path = find_shortest_path(border_center_1, border_center_2, connections)

    print(path[border_size//2])


if __name__ == '__main__':
    run(main)
