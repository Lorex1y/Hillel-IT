import string
import re
def get_string() -> list[str]:
    user_input = input("Enter a string: ")

    #delete all punctuations
    pattern = f"[{re.escape(string.punctuation.replace("'", ''))}\\s]""+"
    words = [w for w in re.split(pattern, user_input) if w]


    if not words or len(words) == 1:
        print("String cannot be empty or contain only punctuation or 1 word")
        return get_string()
    return words

def reversed_string(text: list[str]) -> str:

    reversed_text = text[::-1]


    reversed_text[0] = reversed_text[0].capitalize()
    reversed_text[-1] = reversed_text[-1].lower()
    return " ".join(reversed_text)




def display_result(text: str) -> None:
    print(text)








def main():
    result = reversed_string(get_string())
    display_result(result)


if __name__ == '__main__':
    main()