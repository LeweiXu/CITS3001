#! /usr/bin/env python3

# This implementation is robust to duplicates but still not in-place.


# Partitions xs[lwr:upr] by pivot and returns index of closest pivot to middle
def partition_by(xs: list[int], lwr: int, upr: int, pivot: int) -> int:
    # Separate into less than, equal to, and greater than pivot
    below = [x for x in xs[lwr:upr] if x < pivot]
    equal = [x for x in xs[lwr:upr] if x == pivot]
    above = [x for x in xs[lwr:upr] if x > pivot]
    # Replace range with partitioned order
    xs[lwr:upr] = below + equal + above
    # Find and return the closest pivot to the middle
    mid = (lwr + upr) // 2
    lwr += len(below)
    upr -= len(above)
    if mid < lwr:
        return lwr
    if upr-1 < mid:
        return upr-1
    return mid


def naive_median(xs: list[int]) -> int:
    return sorted(xs)[(len(xs) - 1) // 2]


# Nominates a good pivot value for xs[lwr:upr]
def median_of_medians(xs: list[int], lwr: int, upr: int) -> int:
    # Fall back to different median algorithm if too small
    if upr - lwr <= 5:
        return naive_median(xs[lwr:upr])
    # Compute medians of groups of 5
    groups = [xs[i:i+5] for i in range(lwr, upr-4, 5)]
    medians = list(map(naive_median, groups))
    # Return median of medians
    return quickselect(medians, (len(medians) + 1) // 2)


# Finds the ith order statistic of xs
def quickselect(xs: list[int], i: int) -> int:
    lwr, upr = 0, len(xs)
    while upr - lwr > 1:
        # Partition by recursively selected pivot
        pivot = median_of_medians(xs, lwr, upr)
        mid = partition_by(xs, lwr, upr, pivot)
        if mid == i-1:
            break
        if i-1 < mid:
            upr = mid
        else:
            lwr = mid+1
    return xs[i-1]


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
