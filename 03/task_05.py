
# h and w
while True:
    h_input = input("Enter the height: ")
    w_input = input("Enter the width: ")
    if h_input.isdigit() and w_input.isdigit():
        h_input = int(h_input)
        w_input = int(w_input)
        if h_input > 0 and w_input > 0:
            break
    else: print("\033[31m Invalid Input.\033[0m")


for i in range(h_input):

    for j in range(w_input):
        print("*", end="")
    print()

# trianles

for i in range(h_input):

    for j in range(i+1):
        print("*", end="")
    print()

print()

for i in range(h_input):

    for j in range(h_input-i):
        print("*", end="")
    print()

#square
for i in range(h_input):

    if i == 0 or i == h_input - 1:
        for j in range(h_input):
            print("*", end="")

    else:
        for j in range(h_input):
            if j == 0 or j == h_input - 1:
                print("*", end="")
            else :
                print(" ", end="")
    print()

