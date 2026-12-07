
def number_to_date(user_input):

    if not user_input.isdigit() or not 0 <= int(user_input) <= 8640000:
        return "\033[31mInvalid input\033[0m"
    user_input = int(user_input)
    days, remaining = divmod(user_input, 86400)
    hours, remaining = divmod(remaining, 3600)
    minutes, seconds = divmod(remaining, 60)


    if days % 100 in range(11,15):
        day_correction = "Днів"
    elif days % 10 == 1:
        day_correction = "День"
    elif days % 10 in (2,3,4):
        day_correction = "Дні"
    else:
        day_correction = "Днів"

    return (f"{user_input} -> {days} {day_correction} "
            f"{str(hours).zfill(2)}:{str(minutes).zfill(2)}:{str(seconds).zfill(2)}")





user_input1 = input("Enter the number of seconds: ")
print(number_to_date(user_input1))














