from collections import deque

n = int(input())
maze = [input().strip() for _ in range(n)]

queue = deque([(0, 0, -1, 0)])
visited = [[False for _ in range(n)] for _ in range(n)]
visited[0][0] = True
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while queue:
    x, y, last_direction, i_num = queue.popleft()

    if (x, y) == (n-1, n-1):
        print(i_num)
        break

    for direction, (dx, dy) in enumerate(directions):
        nx, ny = x, y

        while 0 <= nx + dx < n and 0 <= ny + dy < n and maze[nx + dx][ny + dy] != '#':
            nx += dx
            ny += dy

            if not visited[nx][ny]:
                visited[nx][ny] = True
                new_i_num = 0
                if last_direction != direction:
                    new_i_num = i_num + 1
                else:
                    new_i_num = i_num
                queue.append((nx, ny, direction, new_i_num))
