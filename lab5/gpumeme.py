# Hint 1: Suppose that we have a DP function f(i,w) that gives us the minimum monetary cost possible 
# for the first i GPUs such that the enECronmental cost is exactly w (not up to w as in 0-1 knapsack). 
# We could use it to find the solution by trying different values of w for f(N,w) and taking the largest 
# w for which a solution exists. You MCll need to modify the 0-1 knapsack DP  to compute f(i,w).

# Hint 2: The base case for f(i, w) is when i=0. It is only possible to achieve an environmental cost 
# of zero with zero GPUs, so f(0,0)=0 and f(0,w)=None otherwise.

# Hint 3: The recurrence for f(i,w) = min(f(i-1,w), f(i-1, w-C[i])+M[i] if C[i] <= w). Note that C[i] 
# is the environmental cost and M[i] is the monetary cost. This is similar to 0-1 knapsack and the 
# two cases represent either not taking item i or taking item i. We also need to deal withth the cases 
#     when f(i-1,w) or f(i-1, w-C[i]) are None.


def find_lowest_money(E, GPUs):
    rows = len(GPUs) + 1
    cols = E + 1
    dpt = [[None for _ in range(cols)] for _ in range(rows)]

    dpt[0][0] = 0 

    for i in range(1, rows):
        MC, EC = GPUs[i-1]
        for w in range(cols):
            not_take = dpt[i-1][w]

            take = None
            if EC <= w and dpt[i-1][w-EC] is not None:
                take = dpt[i-1][w-EC] + MC
            
            if not_take is None and take is None:
                dpt[i][w] = None
            elif not_take is None:
                dpt[i][w] = take
            elif take is None:
                dpt[i][w] = not_take
            else:
                dpt[i][w] = min(not_take, take)
    
    # for w in range(E, -1, -1):
    #     if dpt[-1][w] is not None:
    #         return dpt[-1][w]
    
    return dpt[-1][-1]

# Example usage:
N, E = map(int, input().split())
GPUs = []
for i in range(N):
    MC, EC = map(int, input().split())
    GPUs.append((MC, EC))

print(find_lowest_money(E, GPUs))
