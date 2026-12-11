import string



def is_palindrome(text: str) -> bool:
    """CHECKS IF A GIVEN STRING IS PALINDROME OR NOT AND RETURNS TRUE OR NOT"""
    text_with_no_punctuation = list(filter(
        lambda i: i not in string.punctuation and not i.isspace(), text))
    text_with_no_punctuation = "".join(i for i in text_with_no_punctuation).lower()

    return text_with_no_punctuation == text_with_no_punctuation[::-1]


assert is_palindrome('A man, a plan, a canal: Panama') == True, 'Test1'
assert is_palindrome('0P') == False, 'Test2'
assert is_palindrome('a.') == True, 'Test3'
assert is_palindrome('aurora') == False, 'Test4'
print("ОК")
