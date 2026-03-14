N, D, W = map(int, input().split())
locs = list(map(int, input().split()))
speeds = list(map(int, input().split()))

wolf_t = D/W

locs.sort(reverse=True)
speeds.sort()

used_speeds = []
escaped = 0
for i in range(N):
    for j in range(N):
        if j in used_speeds:
            continue

        child_t = locs[i]/speeds[j]
        if child_t <= wolf_t:
            escaped += 1
            used_speeds.append(j)
            break

print(N - escaped)