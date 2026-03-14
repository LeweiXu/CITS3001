#! /usr/bin/env python3


# Bottom-up LCS length DP
def lcs_len(X: str, Y: str) -> int:
    rows, cols = len(X) + 1, len(Y) + 1
    dpt = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if X[i-1] == Y[j-1]:  # Note 0-indexing
                dpt[i][j] = dpt[i-1][j-1] + 1
            else:
                dpt[i][j] = max(dpt[i-1][j], dpt[i][j-1])

    return dpt[-1][-1]


# Bottom-up LCS DP
def lcs(X: str, Y: str) -> str:
    rows, cols = len(X) + 1, len(Y) + 1
    dpt = [[0 for _ in range(cols)] for _ in range(rows)]
    parent: list = [[None for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if X[i-1] == Y[j-1]:
                dpt[i][j] = dpt[i-1][j-1] + 1
                parent[i][j] = (i-1, j-1)
            elif dpt[i-1][j] > dpt[i][j-1]:
                dpt[i][j] = dpt[i-1][j]
                parent[i][j] = (i-1, j)
            else:
                dpt[i][j] = dpt[i][j-1]
                parent[i][j] = (i, j-1)

    result = []

    i, j = len(X), len(Y)
    while parent[i][j] != None:
        if X[i-1] == Y[j-1]:
            result.append(X[i-1])
        i, j = parent[i][j]

    return ''.join(reversed(result))


def main():
    X = 'BDCABA'
    Y = 'ABCBDAB'
    print(f'X = {X}')
    print(f'Y = {Y}')
    result = lcs_len(X, Y)
    print(f'lcs_len(X, Y) = {result}')
    result = lcs(X, Y)
    print(f'lcs(X, Y) = {result}')


if __name__ == '__main__':
    main()
