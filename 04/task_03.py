import random

list_1 = [random.randint(0, 9) for i in range(1,10)]

print(list_1)

#replacing the last element to the first position


def func(out_list):
    new_list = []
    zero_list = []

    for item in out_list:
        if item == 0:
            zero_list.append(item)

        else :
            new_list.append(item)
    new_list.extend(zero_list)
    return new_list

print(func(list_1))


