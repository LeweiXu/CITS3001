#! /usr/bin/env python3

# Bucket sort assuming elements in the range [lwr, upr)
def bucket_sort(xs: list[float], lwr=0.0, upr=1.0) -> list[float]:
    def key(x): return int(x * len(xs) / (upr - lwr))
    # Prepare an empty list for each bucket
    blocks = [[] for _ in xs]
    # Separate elements into their blocks
    for x in xs:
        blocks[key(x)].append(x)
    # Sort and concatenate all blocks
    result = []
    for block in blocks:
        block.sort()
        result.extend(block)
    return result


def main():
    xs = [
        0.711,
        0.178,
        0.343,
        0.007,
        0.452,
        0.617,
        0.144,
        0.417,
    ]
    print(xs)
    xs = bucket_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
