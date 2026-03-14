# Hint 3: Our greedy needs to select the largest bacteria whose size is 
# strictly smaller than our own at each step. We can maintain a heap (see 
# Python heapq documentation) of the current set of bacteria that we can 
# eat, and always eat the largest. We can update the heap after each size 
# increase by pre-sorting the list of bacteria, and maintaing an index 
# into the list telling us where the largest bacteria we can currently eat
# is. As we increase our size this index will increase and we can add the
# corresponding bacteria into the heap. Each heap operation is O(log n), 
# and sorting costs O(n log n), so the total complexity is O(n log n). There
# are several other ways to achive an O(n log n) solution. For instance, 
# we can maintain two heaps, one containing the set of eatable bacteria, 
# and one containing the other bacteria. Another possible solution involves
# maintaining a binary search tree and traversing this tree to find the 
# largest bacteria that we can eat in each step, then removing it from the tree.

import heapq
import math

bacnum, size, numhours = map(int, input().split())
bacsizes = list(map(int, input().split()))
bacsizes = sorted(bacsizes)

heap = []

def expandheap(currenti, bacsizes, size, heap):
    for i in range(currenti, len(bacsizes)):
        if bacsizes[i] < size:
            heapq.heappush(heap, -bacsizes[i])
        else:
            return i
    return len(bacsizes)

currenti = expandheap(0, bacsizes, size, heap)

time = 0
while heap and time < numhours:
    eaten = -heapq.heappop(heap)
    size += math.ceil(eaten**0.5)
    time += 1
    currenti = expandheap(currenti, bacsizes, size, heap)

print(size)
