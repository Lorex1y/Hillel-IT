from inspect import isgenerator
from math import isqrt

def prime_generator(end):
    for i in range(end + 1):
        if i <= 1: continue
        if all(i % j != 0 for j in range(2, isqrt(i) + 1)):
            yield i







gen = prime_generator(1)
assert isgenerator(gen) == True, 'Test0'

assert list(prime_generator(10)) == [2, 3, 5, 7], 'Test1'
assert list(prime_generator(15)) == [2, 3, 5, 7, 11, 13], 'Test2'
assert list(prime_generator(29)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], 'Test3'
print('Ok')
