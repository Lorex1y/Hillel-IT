while True:
    user_input = input("Enter a number: ")
    if user_input.isdigit():
        user_input = int(user_input)
        break

pinguin_template = [r'   _~_   ', r'  (o o)  ', r'  / V ' + "\\  ", r' /( _ )' + "\\ ", r'  ^^ ^^  ']

def pinguin(number):
    for w in pinguin_template:
        for i in range(0, number):
            print(w, end= "")
        print()



pinguin(user_input)