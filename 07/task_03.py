def add_one(some_list):

    if not all(isinstance(i,int) and i >= 0 for i in some_list):
        return "Invalid input"
    number = int(''.join(str(i) for i in some_list))
    number += 1

    return list(int(i) for i in str(number))



assert add_one([1, 2, 3, 4]) == [1, 2, 3, 5], 'Test1'
assert add_one([9, 9, 9]) == [1, 0, 0, 0], 'Test2'
assert add_one([0]) == [1], 'Test3'
assert add_one([9]) == [1, 0], 'Test4'
print("ОК")
