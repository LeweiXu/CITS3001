r, c = map(int, input().split())
image = [input().strip() for _ in range(r)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
visited = [[False for _ in range(c)] for _ in range(r)]
parents = [[(-1, -1) for _ in range(c)] for _ in range(r)]
white_sets = []
black_sets = []
adjlist = []

for x in range(r):
    for y in range(c):
        if not visited[x][y]:
            colour = image[x][y]
            if colour == '.':
                colour_sets = white_sets
            else:
                colour_sets = black_sets

            colour_sets.append((x, y))
            current_vertex = len(black_sets + white_sets) - 1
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
                            if (current_vertex, colour) not in adjlist[vertex]:
                                adjlist[vertex].append((current_vertex, colour))
                            if (vertex, image[mx][my]) not in adjlist[current_vertex]:
                                adjlist[current_vertex].append((vertex, image[mx][my]))

adjlist = sorted(adjlist, key=len, reverse=True)
# print(adjlist)
# print(adjlist[0][0][1], adjlist[1][0][1], len(adjlist[0]), len(adjlist[1]))
# print(len(black_sets), len(white_sets))
if len(white_sets) == 0 or len(black_sets) == 0:
    print(0)
elif len(adjlist[0]) == max(len(white_sets), len(black_sets)) and len(adjlist[1]) == 1:
    print(1)
elif (adjlist[0][0][1] == '.' and len(adjlist[0]) == len(white_sets)) or (adjlist[1][0][1] == '.' and len(adjlist[1]) == len(white_sets)):
    print(2)
elif (adjlist[0][0][1] == 'x' and len(adjlist[0]) == len(black_sets)) or (adjlist[1][0][1] == 'x' and len(adjlist[1]) == len(black_sets)):
    print(2)
else:
    print(3)