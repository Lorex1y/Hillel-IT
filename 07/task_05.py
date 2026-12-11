def find_unique_value(some_list):
   if not some_list or not all(isinstance(i, (int, float)) for i in some_list):
      return None
   for i in some_list:
       if some_list.count(i) == 1:
           return i
   return None


assert find_unique_value([1, 2, 1, 1]) == 2, 'Test1'
assert find_unique_value([2, 3, 3, 3, 5, 5]) == 2, 'Test2'
assert find_unique_value([5, 5, 5, 2, 2, 0.5]) == 0.5, 'Test3'
assert find_unique_value([]) == None, 'Test4'
print("ОК")
