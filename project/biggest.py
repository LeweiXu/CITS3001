insert, number = input().split()
insert = int(insert)
inserted = False

for i in range(len(number)):
    if int(number[i]) < insert:
        number = list(number)
        number.insert(i, str(insert))
        print(''.join(number))
        inserted = True
        break

if not inserted:
    number = list(number)
    number.append(str(insert))
    print(''.join(number))

# largest = int(number + str(insert))
# for i in range(len(number)):
#     test = list(number)
#     test.insert(i, str(insert))
#     test = int(''.join(test))
#     if test > largest:
#         largest = test

# print(largest)