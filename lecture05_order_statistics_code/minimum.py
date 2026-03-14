#! /usr/bin/env python3

def minimum(xs: list[int]) -> int:
    result = xs[0]
    for i in range(1, len(xs)):
        if xs[i] < result:
            result = xs[i]
    return result


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(xs)
    xs = minimum(xs)
    print(xs)


if __name__ == '__main__':
    main()
