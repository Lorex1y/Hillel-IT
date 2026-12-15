def pow(x):
    return x ** 2


def some_gen(begin, end, func):
    """
     begin: перший елемент послідовності
     end: кількість елементів у послідовності
     func: функція, яка формує значення для послідовності
    """
    yield begin
    count = 1

    while count < end:
        count += 1
        begin = pow(begin)
        print(begin)
        yield begin




from inspect import isgenerator


gen = some_gen(2, 4, pow)
gen2 = some_gen(3, 3, pow)
assert isgenerator(gen) == True, 'Test1'
assert list(gen) == [2, 4, 16, 256], 'Test2'
assert list(gen2) == [3, 9, 81], 'Test3'
print('OK')
