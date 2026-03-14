#! /usr/bin/env python3

def insertion_sort(xs: list) -> list:
    # Iterate through prefix lengths
    for l in range(1, len(xs)):
        # Insert xs[l] into sorted prefix xs[0:l]
        for i in range(l, 0, -1):
            # xs[i] is element being inserted
            if xs[i] < xs[i-1]:
                # Wrong way around, swap them
                xs[i-1], xs[i] = xs[i], xs[i-1]
            else:
                # xs[i] is in the right spot
                break
        # xs[0:l+1] is now sorted
    return xs


def main():
    xs = [7, 1, 3, 0, 4, 6, 1, 4]
    print(xs)
    xs = insertion_sort(xs)
    print(xs)


if __name__ == '__main__':
    main()
