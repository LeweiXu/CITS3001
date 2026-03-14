#! /usr/bin/env python3

# Returns the DFS discovery and finishing times starting from root
def dfs_times(adjlist: list[list[int]], root=0) -> (list[int], list[int]):
    discovery = [None for _ in adjlist]
    finishing = [None for _ in adjlist]
    time = 0

    def dfs(current: int):
        nonlocal time
        if discovery[current] is None:
            discovery[current] = time
            time += 1
            for neighbour in adjlist[current]:
                dfs(neighbour)
            finishing[current] = time
            time += 1
    dfs(root)
    return (discovery, finishing)


# Returns the DFS discovery and finishing times starting from root
def dfs_times_iterative(adjlist: list[list[int]], root=0) -> (list[int], list[int]):
    discovery = [None for _ in adjlist]
    finishing = [None for _ in adjlist]
    time = 0
    stack = []
    stack.append(root)
    while len(stack) > 0:
        current = stack[-1]
        if discovery[current] is None:
            discovery[current] = time
            time += 1
            for neighbour in adjlist[current]:
                if discovery[neighbour] is None:
                    stack.append(neighbour)
        else:
            stack.pop()
            finishing[current] = time
            time += 1
    return (discovery, finishing)


def main():
    adjlist = [
        [1, 5, 2],
        [5, 0],
        [5, 0, 4],
        [1, 4],
        [0, 2],
        [1, 0, 2],
    ]
    print(f'adjlist = {adjlist}')
    (discovery, finishing) = dfs_times(adjlist, root=1)
    print(f'discovery = {discovery}')
    print(f'finishing = {finishing}')


if __name__ == '__main__':
    main()
