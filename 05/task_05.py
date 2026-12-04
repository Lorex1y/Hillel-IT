import string

def check_hashtage(out_ouput):
    out_ouput = ("#" + "".join(i for i in out_ouput if i not in string.punctuation and i != " "))
    if len(out_ouput) > 140:
        return out_ouput[:140]
    return out_ouput






while True:
    user_input = input("Enter a string: (print stop to stop the execution) ").title()
    if user_input == "stop":
        break
    print(check_hashtage(user_input))





