#! /usr/bin/env python3

def counting_sort(xs: list, key=lambda x: x) -> list:
    # Count occurrences of each key
    k = max(map(key, xs)) + 1
    counts = [0] * k
    for x in xs:
        counts[key(x)] += 1
    # Cumulative sum of counts gives upper bounds of blocks
    for i in range(1, len(counts)):
        counts[i] += counts[i-1]
    # Use bounds to put each item in its spot directly
    result = [0] * len(xs)
    for x in reversed(xs):
        counts[key(x)] -= 1
        result[counts[key(x)]] = x
    return result


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(xs)
    xs = counting_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
