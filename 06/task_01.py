import string

def get_letters(user_input):
    if (len(user_input) == 3
    and user_input[0] in string.ascii_letters
    and user_input[1] == "-"
    and user_input[2] in string.ascii_letters
    ):
        first_index = string.ascii_letters.index(user_input[0])
        second_index = string.ascii_letters.index(user_input[2])

        return string.ascii_letters[first_index:second_index + 1]
    return "\033[31mInvalid input\033[0m"






user_input1 = (input("Enter two letter (format: a-b): ").replace(" ", ""))



print(get_letters(user_input1))

