list_1 = [1,2,3,4,5]
list_2 = [1]
list_3 = [0]
#replacing the last element to the first position


def func(out_list):
    if len(out_list) <= 0:
        return out_list
    else:
        out_list.insert(0, out_list.pop())

        return out_list


print(func(list_1))
print(func(list_2))
print(func(list_3))