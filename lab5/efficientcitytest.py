def is_highly_efficient(N, influences):
    stack = []

    for i in range(1, N + 1):
        L, R = influences[i-1]
        
        while stack and stack[-1][1] < L:
            stack.pop()
        
        if stack and stack[-1][1] >= L:
            # Merge intervals
            L = min(stack[-1][0], L)
            R = max(stack[-1][1], R)
            stack.pop()
        
        stack.append((L, R))
        
        # If after processing, there is a gap, return No with the problematic pair
        if len(stack) > 1 and stack[-2][1] < stack[-1][0]:
            return f"No {i-1} {i}"
    
    return "Yes"

# Example usage
N = int(input())
influences = []
for _ in range(N):
    L, R = map(int, input().split())
    influences.append((L, R))

result = is_highly_efficient(N, influences)
print(result)