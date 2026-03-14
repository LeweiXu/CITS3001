#! /usr/bin/env python3

from quickselect import partition

# This implementation is both robust to duplicates and in-place.


# Partitions xs[lwr:upr] by pivot and returns index of closest pivot to middle
def partition_by(xs: list[int], lwr: int, upr: int, pivot: int) -> int:
    # Move pivots to back
    count = 0
    for i in reversed(range(lwr, upr)):
        if xs[i] == pivot:
            count += 1
            xs[upr-count], xs[i] = xs[i], xs[upr-count]
    # Partition by pivot gives index of last pivot
    # Find index of closest pivot to middle
    u = partition(xs, lwr, upr)
    l = u - count + 1
    m = (lwr + upr) // 2
    return l if m < l else u if u < m else m


# Insertion sort xs[lwr:upr] in-place
def insertion_sort(xs: list, lwr: int, upr: int):
    for l in range(1, upr-lwr):
        for i in reversed(range(lwr, lwr+l)):
            if xs[i] <= xs[i+1]:
                break
            xs[i], xs[i+1] = xs[i+1], xs[i]


# Find index of median of xs[lwr:upr]. May permute xs[lwr:upr].
def naive_median_index(xs: list[int], lwr: int, upr: int) -> int:
    insertion_sort(xs, lwr, upr)
    return (lwr + upr - 1) // 2


# Find median of xs[lwr:upr]. May permute xs[lwr:upr].
def naive_median(xs: list[int], lwr: int, upr: int) -> int:
    return xs[naive_median_index(xs, lwr, upr)]


# Nominates a good pivot value for xs[lwr:upr]
def median_of_medians(xs: list[int], lwr: int, upr: int) -> int:
    # Fall back to different median algorithm if too small
    if upr - lwr <= 5:
        return naive_median(xs, lwr, upr)
    # Compute medians of groups of 5 and swap them to front
    count = 0
    for i in range(lwr, upr-4, 5):
        med = naive_median_index(xs, i, i+5)
        xs[lwr+count], xs[med] = xs[med], xs[lwr+count]
        count += 1
    # Return median of medians
    return quickselect_in_place(xs, lwr, lwr+count, (count + 1) // 2)


# Finds the ith order statistic of xs[lwr:upr]
def quickselect_in_place(xs: list[int], lwr: int, upr: int, i: int) -> int:
    i = lwr + i - 1  # Convert ordinal to index
    while upr - lwr > 1:
        # Partition by recursively selected pivot
        pivot = median_of_medians(xs, lwr, upr)
        mid = partition_by(xs, lwr, upr, pivot)
        if mid == i:
            break
        if i < mid:
            upr = mid
        else:
            lwr = mid+1
    return xs[i]


# Finds the ith order statistic of xs
def quickselect(xs: list[int], i: int) -> int:
    return quickselect_in_place(xs, 0, len(xs), i)


# Sorts xs[lwr:upr]
def quicksort_range(xs: list, lwr: int, upr: int) -> None:
    if upr - lwr > 1:
        # Partition by recursively selected pivot
        pivot = median_of_medians(xs, lwr, upr)
        mid = partition_by(xs, lwr, upr, pivot)
        quicksort_range(xs, lwr, mid)
        quicksort_range(xs, mid+1, upr)


def quicksort(xs: list) -> list:
    quicksort_range(xs, 0, len(xs))
    return xs


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(f'xs = {xs}')
    i = 4
    x = quickselect(xs, i)
    print(f'The {i}th order statistic of xs is {x}')
    xs = quicksort(xs)
    print(f'quicksort(xs) = {xs}')


if __name__ == '__main__':
    main()
