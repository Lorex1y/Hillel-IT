# def is_even(number):
#     if not number: return False
#     even_digits = ['0','2','4','6','8']
#     if str(number)[-1] in even_digits:
#         return True
#     else : return False
#
# assert is_even(2494563894038**2) == True, 'Test1'
# assert is_even(1056897**2) == False, 'Test2'
# assert is_even(24945638940387**3) == False, 'Test3'
# print("OK")


def is_even(number):
    return (number & 1) == 0


assert is_even(2494563894038**2) == True, 'Test1'
assert is_even(1056897**2) == False, 'Test2'
assert is_even(24945638940387**3) == False, 'Test3'
print("OK")
