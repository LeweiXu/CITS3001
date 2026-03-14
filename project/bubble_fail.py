n, b = map(int, input().split())
bubbles = [int(input()) for _ in range(n)]

bubbles.sort()

dp = [[(0, 0, 0)] * (b) for _ in range(n)]
dp[0][0] = (0, 0, bubbles[0])
for i in range(1, n):
    score = (bubbles[i] - bubbles[0])**2
    dp[i][0] = (score, score, bubbles[0])
    
for i in range(1, n):
    for j in range(1, b):
        last_bucket_score = (bubbles[i] - dp[i-1][j][2])**2
        test_score = dp[i-1][j][0] - dp[i-1][j][1] + last_bucket_score
        if dp[i-1][j-1][0] <= test_score:
            dp[i][j] = (dp[i-1][j-1][0], 0, bubbles[i])
        else:
            dp[i][j] = (test_score, last_bucket_score, dp[i-1][j][2])

print(dp[-1][-1][0])