N = int(input())
socks = list(map(int, input().split()))

count_dict = {}

for colour in socks:
    if colour not in count_dict:
        count_dict[colour] = 1
    else:
        count_dict[colour] += 1

missing = 0
for key, value in count_dict.items():
    if value % 2 == 1:
        missing += 1

print(missing)