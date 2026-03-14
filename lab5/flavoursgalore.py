v = int(input())
e = int(input())
adjlist = [[] for _ in range(v)]
for i in range(e):
    start, end = map(int, (input().split()))
    adjlist[start-1].append(end-1)

def kahns(adjlist: list[list[int]]) -> list[int]:
    in_degrees = [0] * len(adjlist)  # Count in-edges for each vertex
    for vs in adjlist:
        for v in vs:
            in_degrees[v] += 1
    sources = [u for u, d in enumerate(in_degrees) if d == 0]
    toposort = []
    while len(sources) > 0:
        u = sources.pop()  # Pick arbitrary source
        toposort.append(u)
        for v in adjlist[u]:  # Maintain degrees and sources
            in_degrees[v] -= 1
            if in_degrees[v] == 0:
                sources.append(v)

    if len(toposort) != len(adjlist):
        return []
    
    return toposort

def longest_paths(adjlist: list[list[int]], toposort: list[int]) -> list[int]:
    dptable = [0] * len(adjlist)
    for u in reversed(toposort):
        if not adjlist[u]:
            dptable[u] = 0
        else:
            dptable[u] = max(dptable[v] for v in adjlist[u]) + 1
    return dptable

toposort = kahns(adjlist)
if toposort == []:
    print(-1)
else:
    dptable = longest_paths(adjlist, toposort)
    print(max(dptable)+1)