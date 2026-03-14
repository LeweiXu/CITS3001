n = int(input())
jenny = input()
answers = input()

def check_points(jenny, answers, n):
    points = 0
    for i in range(n):
        if jenny[i] == answers[i]:
            points += 1
    return points

max_points = check_points(jenny, answers, n)

for from_char in 'ABCDE':
    for to_char in 'ABCDE':
        test = jenny
        test = test.replace(from_char, to_char)
        points = check_points(test, answers, n)
        if points > max_points:
            max_points = points

print(max_points)