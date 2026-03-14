#! /usr/bin/env python3

def distribution_sort(xs: list, key=lambda x: x) -> list:
    # Prepare an empty list for each key
    k = max(map(key, xs)) + 1
    blocks = [[] for _ in range(k)]
    # Separate elements into their blocks
    for x in xs:
        blocks[key(x)].append(x)
    # Concatenate all blocks
    result = []
    for block in blocks:
        result.extend(block)
    return result


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(xs)
    xs = distribution_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
