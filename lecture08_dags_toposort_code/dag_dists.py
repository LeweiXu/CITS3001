#! /usr/bin/env python3

from kahns import kahns as toposort


# Returns list of dists from s to each vertex, or None if no path
def dag_dists(adjlist: list[list[tuple[int, int]]], s: int) -> list:
    order = toposort([[v for v, _ in vs] for vs in adjlist])
    dists: list = [None] * len(adjlist)
    dists[s] = 0
    for u in order:
        if dists[u] is None:
            continue
        for v, w in adjlist[u]:
            if dists[v] is None or dists[u] + w < dists[v]:
                dists[v] = dists[u] + w
    return dists


def main():
    adjlist = [
        [(2, 3)],                  # a
        [(3, 1), (5, 5), (6, 4)],  # b
        [(4, 2), (5, 4)],          # c
        [(6, 2), (7, 1)],          # d
        [(8, 2)],                  # e
        [(8, 1), (9, 2)],          # f
        [(9, 1)],                  # g
        [(9, 3), (10, 5)],         # h
        [],                        # i
        [],                        # j
        [],                        # k
    ]
    print(f'adjlist = {adjlist}')
    dists = dag_dists(adjlist, 1)
    print(f'dists = {dists}')


if __name__ == '__main__':
    main()
