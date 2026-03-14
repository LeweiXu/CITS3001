def merge(A, B, S):
    # Merge two sorted lists A and B into S and count inversions
    i = j = 0
    inversions = 0
    while i + j < len(S):
        if j == len(B) or (i < len(A) and A[i] <= B[j]):
            S[i + j] = A[i]  # copy ith element of A as next item of S
            i += 1
        else:
            S[i + j] = B[j]  # copy jth element of B as next item of S
            inversions += len(A) - i  # count inversions
            j += 1
    return inversions

def mergeSort(S):
    # Sort the elements of list S using merge sort and return inversion count
    n = len(S)
    if n < 2:
        return 0  # list is already sorted, no inversions

    # divide
    mid = n // 2
    S1, S2 = S[:mid], S[mid:]

    # conquer
    inversions = mergeSort(S1)
    inversions += mergeSort(S2)

    # merge results and add inversions
    inversions += merge(S1, S2, S)
    return inversions

count = 0
v1 = input()
v2 = input().split()
for i in range(0, len(v2)):
    v2[i] = int(v2[i])
print(mergeSort(v2))