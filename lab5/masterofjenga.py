R, C, k = map(int, input().split())
grid = []
for i in range(R):
    row = input().split()
    for j in range(C):
        row[j] = int(row[j])
    grid.append(row)

cols = C - k + 1

dpt = [[0] * (cols) for _ in range(R)]
trace = [[-1] * (cols) for _ in range(R)]

for j in range(cols):
    dpt[0][j] = sum(grid[0][j:j+k])

for i in range(1, R):
    for j in range(cols):
        curr_sum = sum(grid[i][j:j+k])
        max_val = 0
        best_prev = -1

        for prev_j in range(max(0, j - k + 1), min(cols, j + k)):
            if dpt[i-1][prev_j] + curr_sum > max_val:
                max_val = dpt[i-1][prev_j] + curr_sum
                best_prev = prev_j

        dpt[i][j] = max_val
        trace[i][j] = best_prev

max_score = max(dpt[-1])
best_j = dpt[-1].index(max_score)

result = [['.'] * C for _ in range(R)]
current_j = best_j
for i in range(R-1, -1, -1):
    for col in range(current_j, current_j + k):
        result[i][col] = 'X'
    current_j = trace[i][current_j]

for row in result:
    print(''.join(row))