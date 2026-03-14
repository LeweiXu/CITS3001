r, c = map(int, input().split())
image = [input().strip() for _ in range(r)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
visited = [[False for _ in range(c)] for _ in range(r)]
parents = [[(-1, -1) for _ in range(c)] for _ in range(r)]
white_sets = []
black_sets = []
adjlist = []

def mark_visited(root_x, root_y, colour, visited, parents, adjlist):
    stack = [(root_x, root_y)]
    visited[root_x][root_y] = True
    
    while stack:
        cx, cy = stack.pop()
        for dx, dy in directions:
            mx, my = cx + dx, cy + dy
            if 0 <= mx < r and 0 <= my < c:
                if not visited[mx][my] and image[mx][my] == colour:
                    visited[mx][my] = True
                    parents[mx][my] = (root_x, root_y)
                    stack.append((mx, my))
                elif visited[mx][my] and image[mx][my] != colour:
                    vertex = -1
                    if parents[mx][my][0] == -1:
                        vertex = parents[mx][my][1]
                    else:
                        px, py = parents[mx][my]
                        vertex = parents[px][py][1]
                    adjlist[vertex].append((root_x, root_y))

for x in range(r):
    for y in range(c):
        if not visited[x][y]:
            colour = image[x][y]
            if colour == '.':
                colour_sets = white_sets
            else:
                colour_sets = black_sets

            colour_sets.append((x, y))
            current_vertex = len(black_sets + white_sets)-1
            parents[x][y] = (-1, current_vertex)
            adjlist.append([])
            
            stack = [(x, y)]
            visited[x][y] = True
            
            while stack:
                cx, cy = stack.pop()
                for dx, dy in directions:
                    mx, my = cx + dx, cy + dy
                    if 0 <= mx < r and 0 <= my < c:
                        if not visited[mx][my] and image[mx][my] == colour:
                            visited[mx][my] = True
                            parents[mx][my] = (x, y)
                            stack.append((mx, my))
                        elif visited[mx][my] and image[mx][my] != colour:
                            vertex = -1
                            if parents[mx][my][0] == -1:
                                vertex = parents[mx][my][1]
                            else:
                                px, py = parents[mx][my]
                                vertex = parents[px][py][1]
                            if current_vertex not in adjlist[vertex] and vertex not in adjlist[current_vertex]:
                                adjlist[vertex].append(current_vertex)
                                adjlist[current_vertex].append(vertex)

from collections import deque

def bfs(adjlist: list[list[int]], root: int = 0) -> list[int]:
    queue = deque()
    seen = [False for _ in adjlist]
    seen[root] = True
    queue.append((root, 0))
    max_depth = 0
    while len(queue) > 0:
        current, current_depth = queue.popleft()
        max_depth = max(current_depth, max_depth)
        for neighbour in adjlist[current]:
            if not seen[neighbour]:
                seen[neighbour] = True
                queue.append((neighbour, current_depth + 1))
    return max_depth

def modified_kahns(adjlist: list[list[int]]) -> int:
    degrees = [len(neighbors) for neighbors in adjlist]
    leaves = [vertex for vertex in range(len(adjlist)) if degrees[vertex] == 1]
    
    remaining = len(adjlist)
    while remaining > 2:
        next_level = []
        for leaf in leaves:
            remaining -= 1
            for neighbour in adjlist[leaf]:
                degrees[neighbour] -= 1
                if degrees[neighbour] == 1:
                    next_level.append(neighbour)
        
        leaves = next_level

    return leaves[0]

if len(black_sets) == 0 or len(white_sets) == 0:
    print(0)
else:
    center = modified_kahns(adjlist)
    print(bfs(adjlist, center))