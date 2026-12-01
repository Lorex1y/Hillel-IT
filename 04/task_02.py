
list_1 = [1,2,3,4,5]
list_2 = [1,2,3,4,5,6]
list_3 = []


# dividing a list
def func(out_list):



    if not out_list:


        return [[],[]]

    middle = ((len(out_list) + 1) // 2)


    return [out_list[:middle], out_list[middle:]]


print(func(list_1))
print(func(list_2))
print(func(list_3))

