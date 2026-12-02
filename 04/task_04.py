import random

list_1 = [random.randint(0, 9) for i in range(1,10)]
print(list_1)
list_2 = []

def func(out_list):
    sum_of_even_indexes = 0

    if not out_list:
        return 0
    for index, item in enumerate(out_list):
        if index % 2 == 0:
            sum_of_even_indexes += item


    return sum_of_even_indexes * out_list[-1]

print(func(list_1))
print(func(list_2))