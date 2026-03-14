L, R = map(int, input().split())

squares = 0
for i in range(1, int(R ** 0.5) + 2):
    square = i ** 2
    if L <= square <= R:
        squares += 1

cubes = 0
for i in range(1, int(R ** (1/3)) + 2):
    cube = i ** 3
    if L <= cube <= R:
        cubes += 1

squbes = 0
for i in range(1, int(R ** (1/6)) + 2):
    sqube = i ** 6
    if L <= sqube <= R:
        squbes += 1

print(squares, cubes, squbes)
