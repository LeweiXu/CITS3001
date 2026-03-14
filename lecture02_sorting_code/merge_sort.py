#! /usr/bin/env python3

def merge(lhs: list, rhs: list) -> list:
    result = []
    # lhs[li] and rhs[ri] are minimum elements not yet in result
    li, ri = 0, 0
    while li < len(lhs) and ri < len(rhs):
        # Append the lesser element
        if lhs[li] <= rhs[ri]:
            result.append(lhs[li])
            li += 1
        else:
            result.append(rhs[ri])
            ri += 1
    # Append any leftovers
    result.extend(lhs[li:] + rhs[ri:])
    return result


def merge_sort(xs: list) -> list:
    # Trivially sorted
    if len(xs) <= 1:
        return xs
    # Cut the list into halves and recursively sort
    mid = len(xs) // 2
    lhs = merge_sort(xs[:mid])
    rhs = merge_sort(xs[mid:])
    # Merge halves back together
    return merge(lhs, rhs)


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(xs)
    xs = merge_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
