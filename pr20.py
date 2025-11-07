#Find the sum of all values in a dictionary.
n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key, value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)
    
total = 0
for k in d:
    total = total + d[k]
    
    
print(f"Total sum of values: {total}")    