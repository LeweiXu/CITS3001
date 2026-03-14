r, c = map(int, input().split())
image = [input() for _ in range(r)]

visited = [[False for _ in range(c)] for _ in range(r)]

white_sets = []
black_sets = []
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

def find_first_false(visited):
    for i, row in enumerate(visited):
        for j, value in enumerate(row):
            if not value:
                return i, j

def mark_visited(visited, root_x, root_y, image, r, c):
    stack = []
    stack.append((root_x, root_y))
    colour = image[root_x][root_y]
    while stack:
        x, y = stack.pop()
        if not visited[x][y]:
            visited[x][y] = True
            for dx, dy in directions:
                mx, my = dx + x, dy + y
                if 0 <= mx < r and 0 <= my < c:
                    if image[mx][my] == colour and not visited[mx][my]:
                        stack.append((mx, my))

while any(False in row for row in visited):
    x, y = find_first_false(visited)
    colour = image[x][y]
    if colour == '.':
        white_sets.append((x, y))
    else:
        black_sets.append((x, y))
    mark_visited(visited, x, y, image, r, c)

def flip(test, start_x, root_y, r, c, directions):
    original_color = test[start_x][root_y]
    new_color = not original_color
    stack = [(start_x, root_y)]
    
    while stack:
        x, y = stack.pop()
        if test[x][y] == original_color:
            test[x][y] = new_color
            for dx, dy in directions:
                mx, my = x + dx, y + dy
                if 0 <= mx < r and 0 <= my < c and test[mx][my] == original_color:
                    stack.append((mx, my))
                    
    return test

def test_all(test, r, c):
    total = 0
    for i in range(r):
        for j in range(c):
            total += test[i][j]
    if total == 0 or total == r * c:
        return False
    else:
        return True

sets = black_sets + white_sets
min_flips = float('inf')
for x, y in sets:
    test = [[True if cell == 'x' else False for cell in row] for row in image]
    flips = 0
    while test_all(test, r, c):
        flip(test, x, y, r, c, directions)
        flips += 1
    if flips < min_flips:
        min_flips = flips

print(min(len(black_sets), len(white_sets), min_flips))