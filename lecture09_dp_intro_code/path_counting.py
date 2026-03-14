#! /usr/bin/env python3

import functools


# Kahn's as helper to find DP order of DAG
def toposort(adjlist: list[list[int]]) -> list[int]:
    result = []
    degree = [0 for _ in adjlist]
    for vs in adjlist:
        for v in vs:
            degree[v] += 1
    todo = [i for i, d in enumerate(degree) if d == 0]
    while todo:
        u = todo.pop()
        result.append(u)
        for v in adjlist[u]:
            degree[v] -= 1
            if degree[v] == 0:
                todo.append(v)
    return result


# Bottom-up DP to count leaf-paths from each vertex in DAG
def num_leaf_paths(adjlist: list[list[int]]) -> list[int]:
    dptable = [0] * len(adjlist)

    for u in reversed(toposort(adjlist)):
        if not adjlist[u]:
            dptable[u] = 1
        else:
            dptable[u] = sum(dptable[v] for v in adjlist[u])

    return dptable


# Top-down DP to count leaf-paths from given vertex in DAG
def __num_leaf_paths_from(adjlist: list[list[int]], root: int) -> int:
    dptable: list[None | int] = [None] * len(adjlist)

    def recurrence(u: int):
        if dptable[u] is not None:
            return dptable[u]
        if not adjlist[u]:
            dptable[u] = 1
        else:
            dptable[u] = sum(recurrence(v) for v in adjlist[u])
        return dptable[u]

    return recurrence(root)


# Top-down DP to count leaf-paths from given vertex in DAG
def num_leaf_paths_from(adjlist: list[list[int]], root: int) -> int:
    @functools.cache
    def recurrence(u: int):
        if not adjlist[u]:
            return 1
        return sum(recurrence(v) for v in adjlist[u])
    return recurrence(root)


def main():
    adjlist = [
        [2],
        [3, 5, 6],
        [4, 5],
        [6, 7],
        [8],
        [8, 9],
        [9],
        [9, 10],
        [],
        [],
        [],
    ]
    print(f'adjlist = {adjlist}')
    result = num_leaf_paths(adjlist)
    print(f'num_leaf_paths(adjlist) = {result}')
    root = 1
    result = num_leaf_paths_from(adjlist, root)
    print(f'num_leaf_paths_from(adjlist, {root}) = {result}')


if __name__ == '__main__':
    main()
