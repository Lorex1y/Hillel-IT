from copy import deepcopy

class Prototype:
    def clone(self):
        return deepcopy(self)

class Document(Prototype):
    def __init__(self, title, author, content, sections, metadata):
        self.title = title
        self.author = author
        self.content = content
        self.sections = sections
        self.metadata = metadata

original = Document(
    "Pirates of the Caribbean ",
    "Oleh",
    ["Movie 1 Desctiprion", "Movie 2 Description"],
    ["Main", "Secondary"],
    ["Adventure, Thriller"]

)

cloned = original.clone()
cloned.author = "ivan"
print(original.author)
print(cloned.author)
cloned.content[1] = "Moo"
print(original.content)
print(cloned.content)