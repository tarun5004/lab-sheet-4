#Remove duplicate values

n = int(input("Enter count: "))
dict = {}
for i in range(n):
    key , value = input(f"Enter key and value for item {i+1}: ").split()
    dict[key] = int(value)
    
unique = {}
values = []

for k in dict:
    if dict[k] not in values:
        unique[k] = dict[k]
        values.append(dict[k])

print("Dictionary with unique values:", unique)