#Count word frequency in a paragraph
input_paragraph = input("Enter a paragraph: ")
words = input_paragraph.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print("Word Frequency:")
for word, count in word_count.items():
    print(f"{word}: {count}")
