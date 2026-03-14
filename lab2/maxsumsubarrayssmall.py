def max_sum_subarray_better(xs: list[int]) -> int:
    best = 0
    for lwr in range(len(xs)):
        total = 0
        # Incrementally grow subarray
        for i in range(lwr, len(xs)):
            total += xs[i]
            best = max(best, total)
    return best

v1 = input()
v2 = input().split()
for i in range(0, len(v2)):
    v2[i] = int(v2[i])
print(max_sum_subarray_better(v2))