from collections import Counter

text = "python python java python c++ java python c++ javascript"

text = text.split()

counter = Counter(text)

for langiage, count in counter.items():
    print(f"{langiage}: {count}")


print("The most common: ", counter.most_common(2))
