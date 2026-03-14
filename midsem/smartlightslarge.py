n = int(input())
lights = input()

presses = [False for _ in range(len(lights) - 2)]

def convert_lights(lights):
    test = list(lights)
    for i in range(len(test)):
        test[i] = int(test[i])
    return test

def switch(test, i):
    for j in range(-1, 2):
        if test[i + j] == 0:
            test[j + j] = 1
        else:
            test[j + j] = 0

test = convert_lights(lights)
for i in range(1, len(lights) - 1):
    if test[i-1] == 1:
        presses[i-1] = True
        switch(test, i)
        print(presses, test)

test = convert_lights(lights)
for i in range(1, len(lights) - 1):
    if presses[i-1]:
        switch(test, i)

if sum(test) == 0:
    print(sum(presses))
else: print(-1)