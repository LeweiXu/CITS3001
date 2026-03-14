import heapq

def solve_platform_game(platforms):
    # Sort platforms by their left endpoint (Li), and use indices for output order
    platforms.sort()
    
    # Priority queue to store platforms based on their right endpoints
    heap = []
    result = []
    
    current_right = -1
    i = 0
    N = len(platforms)
    
    while len(result) < N:
        # Add all platforms whose left boundary is <= current right boundary
        while i < N and (current_right == -1 or platforms[i][0] <= current_right):
            heapq.heappush(heap, (platforms[i][1], platforms[i][2]))  # push (Ri, index)
            i += 1
        
        if not heap:
            # No reachable platforms
            print("NO")
            return
        
        # Jump to the platform with the smallest right endpoint
        current_right, platform_index = heapq.heappop(heap)
        result.append(platform_index)
    
    # Output result if we successfully visit all platforms
    print("YES")
    print(" ".join(map(str, result)))

# Input reading
N = int(input())
platforms = []
for i in range(N):
    Li, Ri = map(int, input().split())
    platforms.append((Li, Ri, i + 1))  # Include original index

solve_platform_game(platforms)
