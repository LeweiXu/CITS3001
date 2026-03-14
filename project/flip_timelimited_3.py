from collections import deque

r, c = map(int, input().split())
image = [input() for _ in range(r)]
visited = [[False] * c for _ in range(r)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

adjlist = []
vertex_dict = {}
white_sets = []
black_sets = []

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

def to_index(x, y, c):
    return x * c + y

cells = DisjointSets(r * c)
for x in range(r):
    for y in range(c):
        if not visited[x][y]:
            colour = image[x][y]
            stack = [(x, y)]
            visited[x][y] = True
            current_vertex = len(adjlist)
            adjlist.append([])
            if colour == '.':
                white_sets.append((x, y))
            else:
                black_sets.append((x, y))
                
            neighbors = set()
            while stack:
                cx, cy = stack.pop()
                index = to_index(cx, cy, c)
                vertex_dict[index] = current_vertex

                for dx, dy in directions:
                    mx, my = cx + dx, cy + dy
                    if 0 <= mx < r and 0 <= my < c:
                        neighbour_i = to_index(mx, my, c)
                        if not visited[mx][my] and image[mx][my] == colour:
                            visited[mx][my] = True
                            cells.union(index, neighbour_i)
                            stack.append((mx, my))
                        elif visited[mx][my] and image[mx][my] != colour:
                            root_neighbor = cells.find(neighbour_i)
                            if root_neighbor not in neighbors:
                                neighbors.add(root_neighbor)
                                neighbor_vertex = vertex_dict[root_neighbor]
                                adjlist[current_vertex].append(neighbor_vertex)
                                adjlist[neighbor_vertex].append(current_vertex)

def bfs(adjlist: list[list[int]], root: int = 0) -> int:
    queue = deque()
    seen = set([root])
    queue.append((root, 0))
    max_depth = 0
    while queue:
        current, depth = queue.popleft()
        max_depth = max(max_depth, depth)
        for neighbor in adjlist[current]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, depth + 1))
    return max_depth

min_flips = float('inf')
for i in range(len(adjlist)):
    flips = bfs(adjlist, i)
    min_flips = min(min_flips, flips)

print(min(len(black_sets), len(white_sets), min_flips))