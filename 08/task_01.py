import string
def popular_words (text, words):
    text = text.lower().split()
    text = [i.strip(string.punctuation) for i in text]
    word_counts = {}
    for i in words:
        word_counts[i] = text.count(i.lower())
    print(word_counts)
    return word_counts

assert popular_words('''When I was One I had just begun When I was Two I was nearly new ''',
                     ['i', 'was', 'three', 'near']) == { 'i': 4, 'was': 3, 'three': 0, 'near': 0 }, 'Test1'
print('OK')
