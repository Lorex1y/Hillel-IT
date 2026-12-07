import math
def multiply_digits(user_input):
    if not user_input.isdigit():
        return "\033[31mInvalid input\033[0m"
    user_input = map(int, user_input)

    result = math.prod(user_input)
    print(result)
    while result > 9:
        user_input = map(int, str(result))
        result = math.prod(user_input)
        print(result)


    return f"The result is {result}"








user_input1 = input("Enter a number: ")
print(multiply_digits(user_input1))