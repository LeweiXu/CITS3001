n = int(input())
lights = input()
switches = len(lights) - 2

presses = [False for _ in range(switches)]
test = list(lights)
for i in range(len(test)):
    test[i] = int(test[i])

def test_presses(test, presses):
    for j in range(len(presses)):
        if presses[j]:
            for k in range(3):
                if test[j + k] == 0:
                    test[j + k] = 1
                else:
                    test[j + k] = 0

for i in range(1, len(lights) - 1):
    switched = False
    if test[i-1] == 1:
        presses[i-1] = True
        for k in range(3):
            if test[i + k - 1] == 0:
                test[i + k - 1] = 1
            else:
                test[i + k - 1] = 0

test = list(lights)
for i in range(len(test)):
    test[i] = int(test[i])
test_presses(test, presses)
if sum(test) == 0:
    print(sum(presses))
else: print(-1)
# 2: 10
# 4: 20
# 8: 20 + 20 + 40 = 80
# 16: 40 + 40 + 80 + 160 = 320
# 32: 80 + 80 + 160 + 320 + 640 = 1280