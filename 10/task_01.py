def get_number() -> int:
    number = input("Enter a number: ")
    try:
        number = int(number)
        if number <= 0:
            print("Number must be positive")
            return get_number()
        return number

    except ValueError:
        print("Please enter a number")
        return get_number()


def multiplication_table_creation(number: int) -> list[list[int]]:
    multiplication_table = []
    start = 1

    while start <= number:
        current_number = []
        for i in range(1, number + 1):
            current_number.append(start * i)
        multiplication_table.append(current_number)


        start += 1
    return multiplication_table


def display_multiplication_table(multiplication_table: list[list[int]]) -> None:
    for list_of_numbers in multiplication_table:
        print(" ".join(map(str, list_of_numbers)))


def main():
    result = multiplication_table_creation(get_number())
    display_multiplication_table(result)




if __name__ == '__main__':
    main()