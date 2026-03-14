from collections import deque

N = int(input())
start = list(input() + 'EE')
end = list(input() + 'EE')

queue = deque()
queue.append([start, 0]) 
visited = set()
visited.add("".join(start))
found = False

while queue:
    current_state, transformation_count = queue.popleft()
    if current_state == end:
        found = True
        print(transformation_count)
        break

    for i in range(N+1):
        if current_state[i] != 'E' and current_state[i + 1] != 'E':
            stones = current_state.copy()

            for j in range(N+1):
                if stones[j] == 'E' and stones[j + 1] == 'E':
                    stones[j], stones[j + 1] = current_state[i], current_state[i + 1]
                    stones[i], stones[i + 1] = 'E', 'E'
                    stones_str = "".join(stones)
                    if stones_str not in visited:
                        visited.add(stones_str)
                        queue.append([stones, transformation_count + 1])
                    break

if not found:
    print(-1)