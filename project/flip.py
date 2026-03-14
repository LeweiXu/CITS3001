from collections import deque

# Disjoints set code taken from Lecture 13: Kruskal's algorithms
class DisjointSets:
    def __init__(self, num_sets: int):
        self.__parent = [i for i in range(num_sets)]
        self.__rank = [0 for _ in range(num_sets)]

    def make_set(self) -> int:
        i = len(self.__parent)
        self.__parent.append(i)
        self.__rank.append(0)
        return i

    def find(self, i: int) -> int:
        # Find the root of i's tree
        root = i
        while self.__parent[root] != root:
            root = self.__parent[root]
        # Make all of i's ancestors children of the root
        curr = i
        while self.__parent[curr] != curr:
            parent = self.__parent[curr]
            self.__parent[curr] = root
            curr = parent
        return root

    def union(self, i: int, j: int):
        i = self.find(i)
        j = self.find(j)
        if i == j:  # Nothing to do, already same set
            return
        if self.__rank[i] < self.__rank[j]:
            i, j = j, i
        self.__parent[j] = i
        self.__rank[i] = max(self.__rank[i], self.__rank[j] + 1)

r, c = map(int, input().split())
image = [input() for _ in range(r)]
regions = DisjointSets(r * c)
visited = [[False] * c for _ in range(r)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
adjlist = []
vertex_set_dict = {}

# # Modified BFS from Lecture 6: graphs
# def bfs(adjlist: list[list[int]], root: int = 0) -> int:
#     queue = deque()
#     seen = [False for _ in adjlist]
#     seen[root] = True
#     queue.append((root, 0))
#     max_depth = 0
#     while queue:
#         current, depth = queue.popleft()
#         max_depth = max(max_depth, depth)
#         for neighbour in adjlist[current]:
#             if not seen[neighbour]:
#                 seen[neighbour] = True
#                 queue.append((neighbour, depth + 1))
#     return max_depth

# Modified Kahns taken from lecture 8: DAGs & Toposort
def modified_kahns(adjlist: list[list[int]]) -> int:
    if len(adjlist) == 1: return 0

    degrees = [len(neighbors) for neighbors in adjlist]
    leaves = [vertex for vertex in range(len(adjlist)) if degrees[vertex] == 1]
    
    remaining = len(adjlist)
    depth = 0
    while remaining > 2:
        next_set = []
        depth += 1
        for leaf in leaves:
            remaining -= 1
            for neighbour in adjlist[leaf]:
                degrees[neighbour] -= 1
                if degrees[neighbour] == 1:
                    next_set.append(neighbour)
        
        leaves = next_set

    return depth

def to_index(x, y):
    return x * c + y

def dfs():
    neighbors = []
    while stack:
        cx, cy = stack.pop()
        index = to_index(cx, cy)
        vertex_set_dict[index] = vertex_c

        for dx, dy in directions:
            mx, my = cx + dx, cy + dy
            if 0 <= mx < r and 0 <= my < c:
                pixel_set_i = to_index(mx, my)
                if not visited[mx][my] and image[mx][my] == colour:
                    visited[mx][my] = True
                    regions.union(index, pixel_set_i)
                    stack.append((mx, my))
                elif visited[mx][my] and image[mx][my] != colour:
                    neighbor_set_i = regions.find(pixel_set_i)
                    if neighbor_set_i not in neighbors:
                        neighbors.append(neighbor_set_i)
                        vertex_n = vertex_set_dict[neighbor_set_i]
                        adjlist[vertex_c].append(vertex_n)
                        adjlist[vertex_n].append(vertex_c)

for x in range(r):
    for y in range(c):
        if not visited[x][y]:

            colour = image[x][y]
            stack = [(x, y)]
            visited[x][y] = True
            vertex_c = len(adjlist)
            adjlist.append([])
                
            dfs()

print(modified_kahns(adjlist))