import random
list_1 = [random.randint(0, 9) for i in range(random.randint(3, 10))]
print(list_1)
new_list = [list_1[0], list_1[2], list_1[-2]]
print(new_list)