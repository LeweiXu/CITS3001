#Yes I had the help of chatgpt but obviously it was very wrong so I had to look through and basically debug the code so I would say this was half me

from collections import deque, defaultdict

def solve_pascals_candy_maze(r, c, k, grid):
    # Directions for moving up, down, left, and right
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Find starting position and candy positions
    start = None
    candies = {}
    for i in range(r):
        for j in range(c):
            if grid[i][j] == 'S':
                start = (i, j)
            elif grid[i][j] in '123456789':
                candies[int(grid[i][j])] = (i, j)
    
    # Precompute reachable cells for each candy using Pascal's tongue
    reachable_by_tongue = defaultdict(set)
    for candy_index, (cx, cy) in candies.items():
        for dx, dy in directions:
            for distance in range(1, k + 1):
                nx, ny = cx + dx * distance, cy + dy * distance
                if 0 <= nx < r and 0 <= ny < c:
                    if grid[nx][ny] == '#':
                        break
                    reachable_by_tongue[(nx, ny)].add(candy_index)
                else:
                    break

    # BFS to find the shortest time to eat all candies in order
    queue = deque([(start[0], start[1], 1, 0)])  # (x, y, candy_index, time)
    visited = set([(start[0], start[1], 1)])
    
    while queue:
        x, y, candy_index, time = queue.popleft()
        
        # If all candies have been eaten
        if candy_index > 9:
            print(time)
            break

        # If Pascal can eat the current candy
        if (x, y) == candies[candy_index]:
            if (x, y, candy_index + 1) not in visited:
                visited.add((x, y, candy_index + 1))
                queue.append((x, y, candy_index + 1, time + 1))
            continue

        # If Pascal can reach the next candy using his tongue
        if candy_index in reachable_by_tongue[(x, y)]:
            if (x, y, candy_index + 1) not in visited:
                visited.add((x, y, candy_index + 1))
                queue.append((x, y, candy_index + 1, time + 1))
            continue

        # Explore adjacent cells
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c and grid[nx][ny] != '#':
                if (nx, ny, candy_index) not in visited:
                    visited.add((nx, ny, candy_index))
                    queue.append((nx, ny, candy_index, time + 1))

# Example usage
r, c, k = map(int, input().split())
grid = [input().strip() for _ in range(r)]
solve_pascals_candy_maze(r, c, k, grid)
