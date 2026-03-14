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

# Modified BFS from Lecture 6: graphs
def bfs(adjlist: list[list[int]], root: int = 0) -> int:
    queue = deque()
    seen = [False for _ in adjlist]
    seen[root] = True
    queue.append((root, 0))
    max_depth = 0
    while queue:
        current, depth = queue.popleft()
        max_depth = max(max_depth, depth)
        for neighbour in adjlist[current]:
            if not seen[neighbour]:
                seen[neighbour] = True
                queue.append((neighbour, depth + 1))
    return max_depth

def modified_kahns(adjlist: list[list[int]]) -> int:
    degrees = [len(neighbors) for neighbors in adjlist]
    leaves = [vertex for vertex in range(len(adjlist)) if degrees[vertex] == 1]
    
    remaining = len(adjlist)
    while remaining > 2:
        next_level = []
        for leaf in leaves:
            remaining -= 1
            for neighbour in adjlist[leaf]:
                degrees[neighbour] -= 1
                if degrees[neighbour] == 1:
                    next_level.append(neighbour)
        
        leaves = next_level

    return leaves[0]

if len(black_sets) == 0 or len(white_sets) == 0:
    print(0)
else:
    center = modified_kahns(adjlist)
    print(bfs(adjlist, center))