"""Check the graph construction on boxes in dimensions one through four."""

from collections import deque
from itertools import product


def search(adjacency, starts, radius=None):
    todo = deque(starts)
    parent, dist = {v: None for v in starts}, {v: 0 for v in starts}
    while todo:
        v = todo.popleft()
        if radius is not None and dist[v] == radius:
            continue
        for w in adjacency[v]:
            if w not in parent:
                parent[w] = v
                dist[w] = dist[v] + 1
                todo.append(w)
    return parent, dist


def check(side, dimension, b):
    graph = {}
    for v in product(range(side), repeat=dimension):
        graph[v] = []
        for axis in range(dimension):
            for delta in [-1, 1]:
                if 0 <= v[axis] + delta < side:
                    graph[v].append(v[:axis] + (v[axis] + delta,) + v[axis + 1 :])

    centres, covered, packing = [], set(), set()
    for v in graph:
        if v not in covered:
            centres.append(v)
            ball = search(graph, [v], b)[1]
            covered.update(ball)
            half = {w for w in ball if ball[w] <= b // 2}
            assert not half.intersection(packing)
            packing.update(half)

    parent, depth = search(graph, centres)
    assert max(depth.values()) <= b
    owner = {}
    tree = {v: [] for v in graph}

    def join(x, y):
        tree[x].append(y)
        tree[y].append(x)

    for v, p in parent.items():
        owner[v] = v if p is None else owner[p]
        if p is not None:
            join(v, p)
    quotient = {v: {} for v in centres}
    for v, neighbours in graph.items():
        for w in neighbours:
            if owner[v] != owner[w]:
                quotient[owner[v]][owner[w]] = (v, w)
    root = centres[0]
    qparent, _ = search(quotient, [root])
    assert len(qparent) == len(centres)
    for v, p in qparent.items():
        if p is not None:
            join(*quotient[v][p])
    path, _ = search(tree, [root])
    assert len(path) == len(graph)
    assert sum(map(len, tree.values())) == 2 * (len(graph) - 1)
    core = {root}
    for v in centres:
        while v not in core:
            core.add(v)
            v = path[v]
    k = len(core) - 1
    assert k <= (2 * b + 1) * (len(centres) - 1)
    return k * (1 + b) ** (dimension - 1) / len(graph)


if __name__ == "__main__":
    for dim, sides in enumerate(
        [[25, 50, 99], [9, 17, 28], [6, 8, 12], [4, 5, 6]], start=1
    ):
        stats = [check(L, dim, b) for L in sides for b in range(min(9, L))]
        print(
            f"dimension {dim}, {len(stats)} cases, largest k(1+b)^(h-1)/N = {max(stats):.6f}"
        )
    print("Separated centres, local paths, spanning trees and core lengths passed.")
