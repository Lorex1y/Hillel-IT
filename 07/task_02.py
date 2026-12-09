def common_elements():
    list_even_3 = [i for i in range(100) if i % 3 == 0]

    list_even_5 = [i for i in range(100) if i % 5 == 0]

    intersection = set(list_even_3).intersection(list_even_5)
    return intersection







assert common_elements() == {0, 75, 45, 15, 90, 60, 30}, 'Test1'
print("OK")
