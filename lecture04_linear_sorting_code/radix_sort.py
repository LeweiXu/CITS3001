#! /usr/bin/env python3

from counting_sort import counting_sort


def radix_sort(xs: list[str]) -> list[str]:
    num_digits = max(map(len, xs))
    # Sort each digit starting from LSD
    for p in range(num_digits):
        # Typically counting sort, but any stable sort will do
        xs = counting_sort(xs, key=lambda x: get_digit(p, x))
    return xs


# Gets the power p digit from the digit string ds
def get_digit(p: int, ds: str) -> int:
    try:
        return int(ds[-p-1])
    except:
        return 0


def main():
    xs = [
        '711',
        '178',
        '343',
        '007',
        '452',
        '617',
        '144',
        '417',
    ]
    print(xs)
    xs = radix_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
