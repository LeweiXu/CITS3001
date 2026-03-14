def insertion_sort_with_inversions(xs: list) -> int:
    inversion_count = 0
    # Iterate through prefix lengths
    for l in range(1, len(xs)):
        # Insert xs[l] into sorted prefix xs[0:l]
        for i in range(l, 0, -1):
            # xs[i] is the element being inserted
            if xs[i] < xs[i-1]:
                # Wrong way around, swap them
                # This is an inversion
                xs[i-1], xs[i] = xs[i], xs[i-1]
                inversion_count += 1
            else:
                # xs[i] is in the right spot
                break
        # xs[0:l+1] is now sorted
    return inversion_count

# Example usage
array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(insertion_sort_with_inversions(array))  # Output: 45
