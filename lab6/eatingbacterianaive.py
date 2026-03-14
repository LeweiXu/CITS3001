bacnum, startsize, numhours = map(int, input().split())
bacsizes = map(int, input().split())
bacsizes = sorted(bacsizes, reverse=True)

size = startsize
for i in range(numhours):
    for j in range(len(bacsizes)):
        if bacsizes[j] < size:
            sqrteaten = bacsizes[j]**0.5
            bacsizes.pop(j)
            if sqrteaten % 1 > 0:
                sqrteaten = int(sqrteaten) + 1
            size += sqrteaten
            break

print(int(size))