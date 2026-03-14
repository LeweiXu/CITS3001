def is_highly_efficient(N, spheres):
    Rmax = spheres[0][1]
    for j in range(1, N):
        Lj, Rj = spheres[j]
        if Rmax < j + 1: 
            return f"No {j} {j + 1}"
        Rmax = max(Rmax, Rj)  
    
    return "Yes"

N = int(input())
spheres = []
for i in range(N):
    L, R = map(int, input().split())
    spheres.append((L, R))

print(is_highly_efficient(N, spheres))
