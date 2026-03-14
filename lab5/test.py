def jenga_max_score(R, C, k, grid):
    # Initialize DP table and the traceback table
    dp = [[0] * (C - k + 1) for _ in range(R)]
    trace = [[-1] * (C - k + 1) for _ in range(R)]

    # Base case: Calculate the score for the first row
    for j in range(C - k + 1):
        dp[0][j] = sum(grid[0][j:j+k])

    # Fill DP table
    for i in range(1, R):
        for j in range(C - k + 1):
            curr_sum = sum(grid[i][j:j+k])
            max_val = 0
            best_prev = -1
            # Check all possible overlapping bricks from the previous row
            for prev_j in range(max(0, j - k + 1), min(C - k + 1, j + k)):
                if dp[i-1][prev_j] + curr_sum > max_val:
                    max_val = dp[i-1][prev_j] + curr_sum
                    best_prev = prev_j
            dp[i][j] = max_val
            trace[i][j] = best_prev

    # Find the maximum score in the last row
    max_score = max(dp[-1])
    best_j = dp[-1].index(max_score)

    # Traceback to find the positions of the bricks
    result = [['.'] * C for _ in range(R)]
    current_j = best_j
    for i in range(R-1, -1, -1):
        for col in range(current_j, current_j + k):
            result[i][col] = 'X'
        current_j = trace[i][current_j]

    # Output the result
    for row in result:
        print(''.join(row))

# Example usage:
R, C, k = map(int, input().split())
grid = []
for _ in range(R):
    grid.append(list(map(int, input().split())))

jenga_max_score(R, C, k, grid)
