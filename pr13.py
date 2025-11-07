#Count the frequency of characters in a string using a dictionary

input_str = input("Enter a string: ")
char_freq = {}
for char in input_str:
    if char in char_freq:
        char_freq[char] += 1
    else:
        char_freq[char] = 1
print(f"Character frequency: {char_freq}")