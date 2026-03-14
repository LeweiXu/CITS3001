#! /usr/bin/env python3

# Returns the DFS preorder visitation order starting from root
def dfs(adjlist: list[list[int]], root: int = 0) -> list[int]:
    order = []
    stack = []
    visited = [False for _ in adjlist]
    stack.append(root)
    while len(stack) > 0:
        current = stack.pop()
        if not visited[current]:
            visited[current] = True
            order.append(current)
            for neighbour in adjlist[current]:
                if not visited[neighbour]:
                    stack.append(neighbour)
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
    order = dfs(adjlist, root=1)
    print(f'DFS order = {order}')


if __name__ == '__main__':
    main()
