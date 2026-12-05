import keyword
import string





def check_variable(out_input):
    if not out_input:
        return False

    if out_input[0].isdigit():
        return False
    elif any(i.isupper() for i in out_input):
        return False
    elif any(i in (string.punctuation).replace("_", "") or i == " " for i in out_input):
        return False
    elif out_input in keyword.kwlist:
        return False
    elif len(out_input) > 1 and all(i == "_" for i in out_input):
        return False
    else:
        return True



while True:
    user_input = input("Enter a variable: (print stop to stop the execution) ")
    if user_input == "stop":
        break
    print(f"{user_input}: {check_variable(user_input)}")







