x = int(input())
count = 0

prime_list = [True] * (x + 1)
prime_list[0] = False
prime_list[1] = False

for i in range(2, x + 1):
    if prime_list[i]:
        for j in range(i ** 2, x + 1, i):
            prime_list[j] = False

print(sum(prime_list))
