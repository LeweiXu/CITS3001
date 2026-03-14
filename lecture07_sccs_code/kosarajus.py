#! /usr/bin/env python3

# fmt: off
# Returns the DFS postorder for the tree rooted at root
def dfs_postorder(adjlist: list[list[int]], visited, root: int) -> list[int]:
    postorder = []
    def dfs(current: int):
        if not visited[current]:
            visited[current] = True
            for neighbour in adjlist[current]:
                dfs(neighbour)
            postorder.append(current)
    dfs(root)
    return postorder
# fmt: on


# Returns the transpose of the given adjacency list
def transpose(adjlist: list[list[int]]) -> list[list[int]]:
    result = [[] for _ in adjlist]
    for u in range(len(adjlist)):
        for v in adjlist[u]:
            result[v].append(u)
    return result


# Returns the SCCs of the given graph
def kosarajus(adjlist: list[list[int]]) -> list[list[int]]:
    # Concatenate trees to find forest DFS postorder
    postorder = []
    visited = [False for _ in adjlist]
    for i in range(len(adjlist)):
        if not visited[i]:
            postorder.extend(dfs_postorder(adjlist, visited, root=i))
    adjlist = transpose(adjlist)
    visited = [False for _ in adjlist]
    # Each tree in forest will be an SCC
    sccs = []
    for i in reversed(postorder):
        if not visited[i]:
            sccs.append(dfs_postorder(adjlist, visited, root=i))
    return sccs


def main():
    adjlist = [
        [1, 4],
        [0, 5],
        [6, 7],
        [2],
        [0, 5],
        [6],
        [5],
        [3],
    ]
    print(f'adjlist = {adjlist}')
    sccs = kosarajus(adjlist)
    print(f'sccs = {sccs}')


if __name__ == '__main__':
    main()
