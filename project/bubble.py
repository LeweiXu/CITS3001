n, b = map(int, input().split())
bubbles = [int(input()) for _ in range(n)]
if n <= b:
    print(0)
    exit()

bubbles.sort()

dp = [[float('inf') for _ in range(b)] for _ in range(n)]

for i in range(0, n):
    dp[i][0] = (bubbles[i] - bubbles[0]) ** 2

for j in range(1, b):
    dp[0][j] = 0

for i in range(1, n):
    for j in range(1, b):
        for k in range(i):
            first_split_score = dp[k][j-1]
            second_split_score = (bubbles[i] - bubbles[k+1]) ** 2
            test = first_split_score + second_split_score
            if test < dp[i][j]:
                dp[i][j] = test

print(dp[-1][-1])
