def insertion_sort(xs: list): 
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
                print(xs, l, i)
                inversion_count += 1
            else:
                # xs[i] is in the right spot
                break
        # xs[0:l+1] is now sorted
    return inversion_count

v1 = input()
v2 = input().split()
for i in range(0, len(v2)):
    v2[i] = int(v2[i])
print(v2)
print(insertion_sort(v2))