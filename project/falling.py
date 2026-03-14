from collections import deque

V, E = map(int, input().split())

edge_list = [[] for _ in range(V)]

for i in range(E):
    start, end = map(int, input().split())
    edge_list[start-1].append(end-1)

def calc_chaos_factor(edge_list, start):
    visited = [start]
    queue = deque()
    queue.append(start)
    count = 0
    while queue:
        current = queue.popleft()
        count += 1
        for neightbour in edge_list[current]:
            if neightbour not in visited:
                visited.append(neightbour)
                queue.append(neightbour)

    return count

chaos_list = []
for i in range(V):
    chaos_list.append(calc_chaos_factor(edge_list, i))

print(" ".join(map(str, chaos_list)))
