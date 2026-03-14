#! /usr/bin/env python3

import functools


# Top-down coin change DP
def coin_change_topdown(amount: int, coins: list[int]) -> int | None:
    @functools.cache
    def recurrence(x: int):
        if x < 0:
            return None
        if x == 0:
            return 0
        best = None
        for c in coins:
            n = recurrence(x-c)
            if n is not None and (best is None or n + 1 < best):
                best = n + 1
        return best
    return recurrence(amount)


# Bottom-up coin change DP
def coin_change_bottomup(amount: int, coins: list[int]) -> int | None:
    dptable: list[int] = [amount + 1] * (amount + 1)  # Sentinel value
    dptable[0] = 0  # Base case

    # Known evaluation order, no need to toposort
    for x in range(1, len(dptable)):
        for c in coins:
            if c <= x:
                dptable[x] = min(dptable[x], dptable[x-c] + 1)

    return dptable[amount] if dptable[amount] <= amount else None


def main():
    amount = 64
    coins = [2, 20, 50]
    print(f'amount = {amount}')
    print(f'coins = {coins}')
    result = coin_change_topdown(amount, coins)
    print(f'coin_change_topdown(amount, coins) = {result}')
    result = coin_change_bottomup(amount, coins)
    print(f'coin_change_bottomup(amount, coins) = {result}')


if __name__ == '__main__':
    main()
