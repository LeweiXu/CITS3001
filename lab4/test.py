from collections import deque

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
    
    # BFS to find the shortest time to eat all candies in order
    queue = deque([(start[0], start[1], 1, 0, [])])  # (x, y, candy_index, time, path)
    visited = set([(start[0], start[1], 1)])
    
    while queue:
        x, y, candy_index, time, path = queue.popleft()
        
        # If all candies have been eaten
        if candy_index > 9:
            print(time)
            # Print the path
            for step in path:
                print(step)
            return
        
        # Check if Pascal can eat the candy using his tongue
        for dx, dy in directions:
            for distance in range(1, k + 1):
                nx, ny = x + dx * distance, y + dy * distance
                if 0 <= nx < r and 0 <= ny < c:
                    if (nx, ny) == candies[candy_index]:
                        if (nx, ny, candy_index + 1) not in visited:
                            visited.add((nx, ny, candy_index + 1))
                            new_path = path + [f"(C) {nx, ny}"]
                            queue.append((nx, ny, candy_index + 1, time + 1, new_path))
                        break
                    elif grid[nx][ny] == '#':
                        break
                else:
                    break

        # Explore adjacent cells
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c and grid[nx][ny] != '#':
                if (nx, ny) == candies[candy_index]:
                    if (nx, ny, candy_index + 1) not in visited:
                        visited.add((nx, ny, candy_index + 1))
                        new_path = path + [f"(C) {nx, ny}"]
                        queue.append((nx, ny, candy_index + 1, time + 1, new_path))
                elif (nx, ny, candy_index) not in visited:
                    visited.add((nx, ny, candy_index))
                    new_path = path + [f"{nx, ny}"]
                    queue.append((nx, ny, candy_index, time + 1, new_path))

# Example usage
r, c, k = map(int, input().split())
grid = [input().strip() for _ in range(r)]
solve_pascals_candy_maze(r, c, k, grid)
