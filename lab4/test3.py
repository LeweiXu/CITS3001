import heapq
from collections import deque, defaultdict

def bfs(grid, start, r, c, k):
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    dist = [[float('inf')] * c for _ in range(r)]
    queue = deque([start])
    dist[start[0]][start[1]] = 0
    
    while queue:
        x, y = queue.popleft()
        current_dist = dist[x][y]
        
        # Explore adjacent cells
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c and grid[nx][ny] != '#' and dist[nx][ny] > current_dist + 1:
                dist[nx][ny] = current_dist + 1
                queue.append((nx, ny))
        
        # Use Pascal's tongue to move k cells in any direction
        for dx, dy in directions:
            for distance in range(1, k + 1):
                nx, ny = x + dx * distance, y + dy * distance
                if 0 <= nx < r and 0 <= ny < c:
                    if grid[nx][ny] == '#':  # Stop at walls
                        break
                    if dist[nx][ny] > current_dist + 1:
                        dist[nx][ny] = current_dist + 1
                        queue.append((nx, ny))
                else:
                    break

    return dist

def solve_pascals_candy_maze(r, c, k, grid):
    # Find starting position and candy positions
    start = None
    candies = {}
    for i in range(r):
        for j in range(c):
            if grid[i][j] == 'S':
                start = (i, j)
            elif grid[i][j] in '123456789':
                candies[int(grid[i][j])] = (i, j)
    
    # Precompute distances from start and all candy positions
    all_positions = [start] + [candies[i] for i in range(1, 10) if i in candies]
    dist = {pos: bfs(grid, pos, r, c, k) for pos in all_positions}
    
    # Initialize DP table
    dp = defaultdict(lambda: float('inf'))
    dp[(start, 1)] = 0
    
    # Priority queue to process the states
    pq = [(0, start, 1)]  # (time, position, candy_index)
    
    while pq:
        time, pos, candy_index = heapq.heappop(pq)
        
        if candy_index > 9:  # All candies collected
            print(time)
            return
        
        next_candy_pos = candies.get(candy_index, None)
        if next_candy_pos and dist[pos][next_candy_pos[0]][next_candy_pos[1]] < float('inf'):
            new_time = time + dist[pos][next_candy_pos[0]][next_candy_pos[1]]
            next_state = (next_candy_pos, candy_index + 1)
            if new_time < dp[next_state]:
                dp[next_state] = new_time
                heapq.heappush(pq, (new_time, next_candy_pos, candy_index + 1))
    

# Example usage
r, c, k = map(int, input().split())
grid = [input().strip() for _ in range(r)]
solve_pascals_candy_maze(r, c, k, grid)
