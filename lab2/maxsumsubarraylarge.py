def max_crossing_sum(arr, left, mid, right):
    left_sum = float('-inf')
    sum = 0
    for i in range(mid, left - 1, -1):
        sum += arr[i]
        if sum > left_sum:
            left_sum = sum

    right_sum = float('-inf')
    sum = 0
    for i in range(mid + 1, right + 1):
        sum += arr[i]
        if sum > right_sum:
            right_sum = sum

    return left_sum + right_sum

def max_subarray_sum(arr, left, right):
    if left == right:
        return max(arr[left], 0)
    mid = (left + right) // 2

    return max(
        max_subarray_sum(arr, left, mid),
        max_subarray_sum(arr, mid + 1, right),
        max_crossing_sum(arr, left, mid, right)
    )

v1 = int(input())
v2 = input().split()
for i in range(0, len(v2)):
    v2[i] = int(v2[i])
print(max_subarray_sum(v2, 0, v1 - 1))