#Invert a dictionary

n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key = input(f"Enter key for item{i+1}:")
    value = int(input(f"Enter value for item{i+1}:"))
    d[key] = value

# Invert the dictionary
inverted = {}
for k in d:
    inverted[d[k]] = k
    
print(f"Inverted dictionary: {inverted}")
# Example: {'a': 1, 'b': 2} => {1: 'a', 2: 'b'}    