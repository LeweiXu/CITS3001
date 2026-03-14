#! /usr/bin/env python3

from fractions import Fraction


# Greedy fractional knapsack
def frac_knapsack(capacity: int, items: list[tuple[int, int]]) -> Fraction:
    # Sort by value to weight ratio, highest first
    items.sort(key=lambda x: Fraction(x[1], x[0]), reverse=True)
    weight = 0
    result = Fraction(0)
    for wi, vi in items:
        d = min(capacity - weight, wi)  # Take as much of item i as we can
        weight += d
        result += d * Fraction(vi, wi)
        if weight == capacity:
            break
    return result


def main():
    capacity = 10
    items = [(3, 10), (3, 15), (4, 8), (2, 10), (5, 12), (1, 8)]
    print(f'capacity = {capacity}')
    print(f'items = {items}')
    result = frac_knapsack(capacity, items)
    print(f'frac_knapsack(capacity, items) = {result}')


if __name__ == '__main__':
    main()
