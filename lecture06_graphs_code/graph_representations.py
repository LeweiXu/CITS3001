#! /usr/bin/env python3

# Edge set (or really map) representation
V = {'A', 'B', 'C', 'D'}
E = {
    ('A', 'B'): 0,
    ('B', 'C'): 2,
    ('C', 'A'): -1,
    ('C', 'B'): 5,
    ('C', 'D'): 4,
}


# fmt: off
# Adjacency matrix representation
# V = [0, 4) such that A = 0, B = 1, etc.
# adjmat[u][v] = w(u, v)
adjmat = [
    [None, 0,    None, None],
    [None, None, 2,    None],
    [-1,   5,    None, 4   ],
    [None, None, None, None],
]
# fmt: on


# Adjacency list representation
# V = [0, 4) such that A = 0, B = 1, etc.
# adjlist[u] = { (v, w(u, v)) | (u, v) in E }
adjlist = [
    [(1, 0)],
    [(2, 2)],
    [(0, -1), (1, 5), (3, 4)],
    [],
]


# Adjacency map representation
adjmap = {
    'A': {'B': 0},
    'B': {'C': 2},
    'C': {
        'A': -1,
        'B': 5,
        'D': 4,
    },
    'D': {},
}
