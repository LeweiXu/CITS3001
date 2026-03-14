#! /usr/bin/env python3

from collections import deque


# Returns the BFS visitation order starting from root
def bfs(adjlist: list[list[int]], root: int = 0) -> list[int]:
    order = []
    queue = deque()
    seen = [False for _ in adjlist]
    seen[root] = True
    queue.append(root)
    while len(queue) > 0:
        current = queue.popleft()
        order.append(current)
        for neighbour in adjlist[current]:
            if not seen[neighbour]:
                seen[neighbour] = True
                queue.append(neighbour)
    return order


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
    order = bfs(adjlist, root=1)
    print(f'BFS order = {order}')


if __name__ == '__main__':
    main()
