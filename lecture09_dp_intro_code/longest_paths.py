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


# Bottom-up DP to find longest path from each vertex in DAG
def longest_paths(adjlist: list[list[int]]) -> list[int]:
    dptable = [0] * len(adjlist)

    for u in reversed(toposort(adjlist)):
        if not adjlist[u]:
            dptable[u] = 0
        else:
            dptable[u] = max(dptable[v] for v in adjlist[u]) + 1

    return dptable


# Top-down DP to find longest path from given vertex in DAG
def longest_path_from(adjlist: list[list[int]], root: int) -> int:
    @functools.cache
    def recurrence(u: int):
        if not adjlist[u]:
            return 0
        return max(recurrence(v) for v in adjlist[u]) + 1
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
    result = longest_paths(adjlist)
    print(f'longest_paths(adjlist) = {result}')
    root = 1
    result = longest_path_from(adjlist, root)
    print(f'longest_path_from(adjlist, {root}) = {result}')


if __name__ == '__main__':
    main()
