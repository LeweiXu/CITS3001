n = int(input())
r_sums = list(map(int, input().split()))
c_sums = list(map(int, input().split()))

art = [[0 for _ in range(n)] for _ in range(n)]
for r in range(n):
    for c in range(n):
        take = min(r_sums[r], c_sums[c])
        art[r][c] = take
        r_sums[r] -= take
        c_sums[c] -= take
    
if sum(r_sums) != 0 or sum(c_sums) != 0:
    print(-1)
else:
    for line in art:
        print(" ".join(map(str, line)))