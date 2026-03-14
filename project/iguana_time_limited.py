import heapq

n = int(input())
maze = [input() for _ in range(n)]

pq = [(0, 0, 0)]
visited = [(0, 0, 0)]

def get_possible_moves(maze, x, y):
    moves = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dx, dy in directions:
        nx, ny = x, y
        while True:
            nx += dx
            ny += dy
            if nx < 0 or nx >= n or ny < 0 or ny >= n or maze[nx][ny] == '#':
                break
            moves.append((nx, ny))
    return moves

def better_or_not_visited(i_num, nx, ny, visited):
    for i in range(len(visited)):
        if visited[i][1] == nx and visited[i][2] == ny:
            if visited[i][0] > i_num:
                return True
            return False
    return True

while pq:
    i_num, x, y = heapq.heappop(pq)

    if (x, y) == (n-1, n-1):
        print(i_num)
        break

    for nx, ny in get_possible_moves(maze, x, y):
        if better_or_not_visited(i_num+1, nx, ny, visited):
            visited.append((i_num+1, nx, ny))
            heapq.heappush(pq, (i_num+1, nx, ny))