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
visited = [[False] * c for _ in range(r)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

global black_count
black_count = 0
white_count = 0
vertex_dict = {}
black_adjlist = []
white_adjlist = []
ds = DisjointSets(r*c)

# Partitions xs[lwr:upr] by xs[upr-1] and returns index of the pivot
def partition(xs: list[int], lwr: int, upr: int) -> int:
    # Select last element as pivot
    pivot = xs[upr-1]
    # Scan over list and swap any element <= pivot down
    mid = lwr
    for i in range(lwr, upr):
        if xs[i] <= pivot:
            xs[mid], xs[i] = xs[i], xs[mid]
            mid += 1
    # Pivot will have been last element swapped down
    return mid-1

# Finds the ith order statistic of xs given it is in xs[lwr:upr]
def quickselect_range(xs: list[int], i: int, lwr: int, upr: int) -> int:
    mid = partition(xs, lwr, upr)  # Same as quicksort
    # If result is in final location, we are done
    if mid == i-1:
        return xs[mid]
    # Otherwise recurse into whichever side the target is on
    if i-1 < mid:
        return quickselect_range(xs, i, lwr, mid)
    else:
        return quickselect_range(xs, i, mid+1, upr)

# Finds the ith order statistic of xs
def quickselect(xs: list[int], i: int) -> int:
    return quickselect_range(xs, i, 0, len(xs))

def to_index(x, y):
    return x * c + y

def explore(rx, ry):
    global black_count, white_count

    current_colour = image[rx][ry]
    stack = [(rx, ry)]
    visited[rx][ry] = True
    neighbours = set()

    current_vertex_i = -1
    if current_colour == 'x':
        current_vertex_i = black_count
        black_count += 1
        black_adjlist.append([])
    else:
        current_vertex_i = white_count
        white_count += 1
        white_adjlist.append([])

    current_set_root = to_index(rx, ry)
    vertex_dict[current_set_root] = current_vertex_i

    while stack:
        cx, cy = stack.pop()
        
        for dx, dy in directions:
            mx, my = cx + dx, cy + dy

            if 0 <= mx < r and 0 <= my < c:
                adjacent_index = to_index(mx, my)

                if not visited[mx][my] and image[mx][my] == current_colour:
                    visited[mx][my] = True
                    ds.union(current_set_root, adjacent_index)
                    stack.append((mx, my))
                elif visited[mx][my] and image[mx][my] != current_colour:
                    neighbour_set_root = ds.find(adjacent_index)
                    if neighbour_set_root not in neighbours:
                        neighbours.add(neighbour_set_root)
                        neighbour_vertex_i = vertex_dict[neighbour_set_root]
                        
                        if current_colour == 'x':
                            white_adjlist[neighbour_vertex_i].append(current_vertex_i)
                            black_adjlist[current_vertex_i].append(neighbour_vertex_i)
                        else:
                            black_adjlist[neighbour_vertex_i].append(current_vertex_i)
                            white_adjlist[current_vertex_i].append(neighbour_vertex_i)
    
    return neighbours
                    

for x in range(r):
    for y in range(c):
        if not visited[x][y]:
            visited_neighbours = explore(x, y)

black_lengths = [len(sublist) for sublist in black_adjlist]
white_lengths = [len(sublist) for sublist in white_adjlist]

if white_count == 0 or black_count == 0:
    print(0)
    exit()

white_max_neighbours = quickselect(white_lengths, len(white_lengths))
black_max_neighbours = quickselect(black_lengths, len(black_lengths))

# if white_max_neighbours == black_count:
#     if black_max_neighbours == white_count:
#         if black_max_neighbours <

# print(black_adjlist, white_adjlist)
# print(black_count, white_count)
# print(white_max_neighbours, black_max_neighbours)
max_neighbours = -1
max_colour = ''
if white_max_neighbours >= black_max_neighbours:
    max_neighbours = white_max_neighbours
    max_colour = '.'

else:
    max_neighbours = black_max_neighbours
    max_colour = 'x'
    # print(black_max_neighbours, white_max_neighbours)
if max_colour == '.':
    if max_neighbours == black_count and black_max_neighbours == 1:
        print(1)
        exit()
elif max_colour == 'x':
    if max_neighbours == white_count and white_max_neighbours == 1:
        print(1)
        exit()

if white_max_neighbours == black_count or black_max_neighbours == white_count:
    print(2)
else:
    print(min(white_count, black_count, 2 + min(white_count - black_max_neighbours, black_count - white_max_neighbours)))