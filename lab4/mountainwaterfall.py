R, C = map(int, input().split())

config = []
for i in range(R):
    config.append(list(input()))

visited = [[False for _ in range(C)] for _ in range(R)]
roots = []
for i in range(R):
    for j in range(C):
        if config[i][j] == '*':
            roots.append([i, j])

stack = []
for root in roots:
    stack.append(root)

while len(stack) > 0:
    current = stack.pop()
    if not visited[current[0]][current[1]]:
        visited[current[0]][current[1]] = True
        config[current[0]][current[1]] = '*'
        if config[current[0]+1][current[1]] == 'o':
            # print(current[0]-1, current[1])
            # print(config[current[0]-1][current[1]])
            # print(config)
            if config[current[0]][current[1]-1] != 'o' and not visited[current[0]][current[1]-1]:
                stack.append([current[0], current[1]-1])
            if config[current[0]][current[1]+1] != 'o' and not visited[current[0]][current[1]+1]:
                stack.append([current[0], current[1]+1])
        elif config[current[0]+1][current[1]] == '.' and not visited[current[0]+1][current[1]]:
                stack.append([current[0]+1, current[1]])

for i in config:
    s = ''.join(i)
    print(s)
