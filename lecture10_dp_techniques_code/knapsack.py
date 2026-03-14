#! /usr/bin/env python3


# Bottom-up knapsack DP
def knapsack(capacity: int, items: list[tuple[int, int]]) -> int:
    rows, cols = len(items) + 1, capacity + 1
    dpt = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        wi, vi = items[i-1]
        for w in range(1, cols):
            if w < wi:
                dpt[i][w] = dpt[i-1][w]
            else:
                dpt[i][w] = max(dpt[i-1][w], dpt[i-1][w-wi] + vi)

    return dpt[-1][-1]


# Bottom-up knapsack DP
def knapsack_opt(capacity: int, items: list[tuple[int, int]]) -> int:
    dpt = [0 for _ in range(capacity + 1)]

    for wi, vi in items:
        for w in reversed(range(wi, len(dpt))):
            dpt[w] = max(dpt[w], dpt[w-wi] + vi)

    return dpt[-1]


def main():
    capacity = 8
    items = [(1, 2), (3, 4), (5, 7), (7, 10)]
    print(f'capacity = {capacity}')
    print(f'items = {items}')
    result = knapsack(capacity, items)
    print(f'knapsack(capacity, items) = {result}')
    result = knapsack_opt(capacity, items)
    print(f'knapsack_opt(capacity, items) = {result}')


if __name__ == '__main__':
    main()
