n = int(input())
volumes = list(map(int, input().split()))
ints = []
for i in range(n):
    ints.append(input())

loudest = -1
loudest_int = ''

for integer in ints:
    total = 0
    for digit in integer:
        total += volumes[int(digit)]
    volume = total/9

    if volume > loudest:
        loudest = volume
        loudest_int = integer

print(loudest_int)