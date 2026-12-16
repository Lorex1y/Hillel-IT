from collections import Counter


def check_if_duplicates() -> None:
    user_input = input("Enter a text: ")


    duplicates = set()
    cnt = Counter(user_input)
    for k, v in cnt.items():
        if v > 1:
            duplicates.add(k)

    if not duplicates:

        print ("All symbols are unique")
    else :
        duplicates_len = len(duplicates)
        duplicates = ", ".join(duplicates)
        print(f"{duplicates} are duplicates") if duplicates_len > 1 else print(f"{duplicates} is a duplicate")





def main() -> None:
    check_if_duplicates()



if __name__ == '__main__':
    main()