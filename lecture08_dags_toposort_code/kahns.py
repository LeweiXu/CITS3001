#! /usr/bin/env python3


# Returns a toposort of the given DAG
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
    return toposort


def main():
    adjlist = [
        [2],        # a
        [3, 5, 6],  # b
        [4, 5],     # c
        [6, 7],     # d
        [8],        # e
        [8, 9],     # f
        [9],        # g
        [9, 10],    # h
        [],         # i
        [],         # j
        [],         # k
    ]
    print(f'adjlist = {adjlist}')
    toposort = kahns(adjlist)
    print(f'toposort = {toposort}')


if __name__ == '__main__':
    main()
