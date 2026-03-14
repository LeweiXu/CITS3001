#! /usr/bin/env python3


def toposort_dfs_recursive(adjlist: list[list[int]]) -> list[int]:
    toposort = []
    visited = [False] * len(adjlist)

    def dfs(u: int):
        if visited[u]:
            return
        visited[u] = True
        for v in adjlist[u]:
            dfs(v)
        toposort.append(u)  # Postorder

    for u in range(len(adjlist)):
        dfs(u)  # Make sure every vertex is visited
    toposort.reverse()
    return toposort


def toposort_dfs_iterative(adjlist: list[list[int]]) -> list[int]:
    toposort = []
    visited = [0] * len(adjlist)  # Number of times popped
    stack = list(range(len(adjlist)))  # Make sure every vertex is visited
    while len(stack) > 0:
        u = stack.pop()
        if visited[u] == 0:  # Preorder operation
            stack.append(u)
            for v in adjlist[u]:
                stack.append(v)
        elif visited[u] == 1:  # Postorder operation
            toposort.append(u)
        visited[u] += 1  # Increment visit counter
    toposort.reverse()
    return toposort


def main():
    adjlist = [
        [2],        # a
        [3, 5, 6],  # b
        [4, 5],     # c
        [6, 7],     # d
        [8],        # e
        [8, 9],     # f
        [9],        # g
        [9, 10],    # h
        [],         # i
        [],         # j
        [],         # k
    ]
    print(f'adjlist = {adjlist}')
    toposort = toposort_dfs_recursive(adjlist)
    print(f'toposort_dfs_recursive(adjlist) = {toposort}')
    toposort = toposort_dfs_iterative(adjlist)
    print(f'toposort_dfs_iterative(adjlist) = {toposort}')


if __name__ == '__main__':
    main()
