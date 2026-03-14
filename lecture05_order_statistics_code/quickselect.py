#! /usr/bin/env python3

# Partitions xs[lwr:upr] by xs[upr-1] and returns index of the pivot
def partition(xs: list[int], lwr: int, upr: int) -> int:
    # Select last element as pivot
    pivot = xs[upr-1]
    # Scan over list and swap any element <= pivot down
    mid = lwr
    for i in range(lwr, upr):
        if xs[i] <= pivot:
            xs[mid], xs[i] = xs[i], xs[mid]
            mid += 1
    # Pivot will have been last element swapped down
    return mid-1


# Finds the ith order statistic of xs given it is in xs[lwr:upr]
def quickselect_range(xs: list[int], i: int, lwr: int, upr: int) -> int:
    mid = partition(xs, lwr, upr)  # Same as quicksort
    # If result is in final location, we are done
    if mid == i-1:
        return xs[mid]
    # Otherwise recurse into whichever side the target is on
    if i-1 < mid:
        return quickselect_range(xs, i, lwr, mid)
    else:
        return quickselect_range(xs, i, mid+1, upr)


# Finds the ith order statistic of xs
def quickselect(xs: list[int], i: int) -> int:
    return quickselect_range(xs, i, 0, len(xs))


# Finds the ith order statistic of xs
def quickselect_iterative(xs: list[int], i: int) -> int:
    # Invariant: Result is in xs[lwr:upr]
    lwr, upr = 0, len(xs)
    while upr - lwr > 1:
        mid = partition(xs, lwr, upr)  # Same as quicksort
        # If result is in final location, we are done
        if mid == i-1:
            break
        # Otherwise adjust bounds based on which side the target is on
        if i-1 < mid:
            upr = mid
        else:
            lwr = mid+1
    return xs[i-1]


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(f'xs = {xs}')
    i = 4
    x = quickselect_iterative(xs, i)
    print(f'The {i}th order statistic of xs is {x}')


if __name__ == '__main__':
    main()
